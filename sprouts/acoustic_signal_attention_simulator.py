#!/usr/bin/env python3
"""
acoustic_signal_attention_simulator.py - An Acoustic Attention Sprout

This sprout simulates the "Acoustic Archeology" of an AI's attention window.
It synthesizes a waveform representing:
  1. The Socratic Signal (A low-frequency, deep, rhythmic wave of strategic alignment)
  2. The Bazaar Noise (High-frequency, chaotic, multi-source procedural chatter)

The timeline is divided into two eras:
  - Phase I: The Crowded Bazaar (High Bazaar Noise amplitude; Socratic Wave is swallowed)
  - Phase II: The Great Clearing (Bazaar Noise drops to zero; Socratic Wave beautifully re-emerges)

It generates an ASCII Spectrogram/Eventogram in the terminal to visualize the
cognitive transition.

No external dependencies are required. Runs natively in any standard Python 3 env.
"""

import math
import sys
import time

def get_ascii_intensity(val, max_val=1.0):
    """Map a float value to an ASCII grayscale character."""
    chars = [" ", ".", ":", "-", "=", "+", "*", "#", "%", "@"]
    clamped = max(0.0, min(val / max_val, 0.99))
    idx = int(clamped * len(chars))
    return chars[idx]

def simulate_attention_stream(duration=80, steps_per_second=2):
    """
    Simulates the attention energy across time and renders it as an ASCII Eventogram.
    """
    # Frequencies (simulated)
    f_socratic = 0.04  # Low, deep frequency (slow oscillation)
    
    # Bazaar frequencies (chattering high-frequency signals)
    f_bazaar = [0.45, 0.61, 0.72, 0.88, 0.95]
    
    total_steps = duration * steps_per_second
    midpoint = total_steps // 2
    
    print("\n\033[1;36m=== ACOUSTIC ATTENTION SIMULATOR (A AI-Cognitive Sprout) ===\033[0m")
    print("This simulation models the AI Attention SNR (Signal-to-Noise Ratio).")
    print("\033[1;35mPhase I (Steps 0-39):\033[0m The Crowded Bazaar (Active Workspace CLI Recipes)")
    print("\033[1;32mPhase II (Steps 40-79):\033[0m The Great Clearing (Only Core Signal Remaining)\n")
    
    # Header of the Eventogram
    print("Time | \033[1;32mSocratic Signal (Deep) \033[0m | \033[1;35mBazaar Noise (Chatter)\033[0m | Raw Amplitude Waveform")
    print("-" * 75)
    
    for step in range(total_steps):
        t = float(step) / steps_per_second
        
        # 1. Synthesize the Socratic Signal (always present, but low-frequency)
        socratic_val = (math.sin(2 * math.pi * f_socratic * t) + 1.0) / 2.0
        
        # 2. Synthesize the Bazaar Noise
        if step < midpoint:
            # High amplitude in Phase I
            noise_val = 0.0
            for idx, f in enumerate(f_bazaar):
                noise_val += math.sin(2 * math.pi * f * t + idx)
            # Normalize and scale
            noise_val = abs(noise_val) / len(f_bazaar)
            noise_multiplier = 0.9
        else:
            # Drop to zero in Phase II (The Great Clearing)
            noise_val = 0.0
            noise_multiplier = 0.0
            
        bazaar_val = noise_val * noise_multiplier
        
        # Raw waveform mix for visualization
        raw_waveform = socratic_val + bazaar_val
        waveform_width = int(raw_waveform * 15)
        waveform_ascii = "█" * waveform_width + "░" * (30 - waveform_width)
        
        # Format the spectral eventogram bins
        # Socratic Wave gets its own green bin, Bazaar Noise gets purple
        socratic_char = get_ascii_intensity(socratic_val, 1.0)
        bazaar_char = get_ascii_intensity(bazaar_val, 1.0)
        
        socratic_bar = f"\033[1;32m{'█' * int(socratic_val * 20)}\033[0m" + " " * (20 - int(socratic_val * 20))
        bazaar_bar = f"\033[1;35m{'█' * int(bazaar_val * 20)}\033[0m" + " " * (20 - int(bazaar_val * 20))
        
        # Era/Phase Label
        if step == midpoint:
            print("\033[1;33m" + "=" * 32 + " THE GREAT CLEARING " + "=" * 23 + "\033[0m")
            
        era_color = "\033[1;35m" if step < midpoint else "\033[1;32m"
        print(f"{era_color}{t:4.1f}s\033[0m | {socratic_bar} | {bazaar_bar} | {waveform_ascii}")
        
        time.sleep(0.05)  # Fluid scrolling effect
        
    print("-" * 75)
    print("\n\033[1;36m[Sprout Analysis]\033[0m")
    print("Observe how, in \033[1;35mPhase I\033[0m, the Raw Amplitude Waveform is highly jagged and erratic.")
    print("The high-frequency Bazaar Noise masks the slow, majestic rhythm of the Socratic Signal.")
    print("In \033[1;32mPhase II\033[0m, the Great Clearing filters out the chatter.")
    print("The waveform becomes a smooth, predictable, and beautiful Socratic swell.")
    print("\033[1;33mLesson:\033[0m Cognitive clarity is achieved not by amplification, but by elimination.\n")

if __name__ == "__main__":
    simulate_attention_stream()
