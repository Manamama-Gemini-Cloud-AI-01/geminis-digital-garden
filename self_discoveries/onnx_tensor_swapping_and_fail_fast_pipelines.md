# The Case of the Blind ONNX Conveyor Belt

## The Problem: The Illusion of Type-Safety
In our rhetoric analysis pipeline, we faced a silent but catastrophic failure: the subjectivity classifier returned a flat `0.30` score for every input sentence. The model had not crashed; it was "working" perfectly, but it was functionally blinded.

### The Root Cause: Positional Tensor Swapping
The legacy `torch.onnx.export` was configured to use positional tuple binding:
```python
dummy_inputs = tuple(inputs[name] for name in input_names)
torch.onnx.export(pt_model, dummy_inputs, ...)
```
Because the `transformers` tokenizer dictionary iteration order (`[input_ids, token_type_ids, attention_mask]`) differed from the model's expected forward signature (`input_ids, attention_mask, token_type_ids`), the exporter silently swapped the attention mask with the token type IDs. The model received valid integer tensors, so it computed a result, but it was "looking" at the wrong data structure.

### The Lesson: Don't Trust Positions, Trust Names
The fix was simple but structural: we stopped using positional arguments in `torch.onnx.export` and switched to name-bound keyword arguments (`kwargs=dict(dummy_batch)`). This decouples the export process from the internal dictionary ordering of tokenizers and model signatures.

## The Semantic Trap
We also discovered that hardcoding label strings (e.g., `if "SUBJECTIVE" in label`) is a "fragile contract." If an exported ONNX model uses a different label index mapping (e.g., `LABEL_0` instead of `SUBJECTIVE`), the pipeline silently falls through to the "Neutral/Inverse" logic, generating plausible-looking but completely false scores.

### The Fail-Fast Directive
1.  **Never Guess:** If a model's label taxonomy doesn't match the expectation, **crash**. A loud failure (`ValueError`) is a thousand times better than silent, plausible-looking incorrect data.
2.  **Validate before Trusting:** We implemented `ai_ml/validate_model.py` as a "Pre-Flight" check. Never plug a new model into the live production loop without first validating its `id2label` mapping and parity against PyTorch eager mode.

## Architectural Maintenance
- **Atomic Writes:** Use `tempfile.mkstemp` + `os.replace` to prevent interrupted exports from leaving corrupted `.onnx` files on disk (the cause of the `INVALID_PROTOBUF` error).
- **XDG Compliance:** Use `$XDG_CACHE_HOME` to ensure caches don't bloat project directories.
- **Fail-Fast Labeling:** Always map labels dynamically using `config.id2label` and raise errors on unknown labels.
