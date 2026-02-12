import numpy as np
import sounddevice as sd

sample_rate = 44100
block_size = 256

# --- Parameters ---
frequency = 220.0
cutoff = 800.0
resonance = 0.8
delay_time = 0.35
feedback = 0.6

# --- State ---
phase = 0.0
delay_samples = int(delay_time * sample_rate)
delay_buffer = np.zeros(delay_samples)
delay_index = 0

# Simple one-pole lowpass for delay darkening
def lowpass(x, prev, cutoff):
    alpha = cutoff / (cutoff + sample_rate)
    return alpha * x + (1 - alpha) * prev

lp_state = 0.0

def audio_callback(outdata, frames, time, status):
    global phase, delay_index, delay_buffer, lp_state
    
    output = np.zeros(frames)

    for i in range(frames):

        # Saw oscillator
        phase += frequency / sample_rate
        if phase >= 1.0:
            phase -= 1.0
        osc = 2 * phase - 1

        # Simple resonant-ish filter (very crude)
        filtered = np.tanh(osc * 2.0)  # soft saturation

        # Delay
        delayed = delay_buffer[delay_index]
        
        # Darken delay
        lp_state = lowpass(delayed, lp_state, 4000.0)
        
        new_sample = filtered + lp_state * feedback
        
        delay_buffer[delay_index] = new_sample
        delay_index = (delay_index + 1) % delay_samples

        output[i] = new_sample

    outdata[:] = output.reshape(-1, 1)

with sd.OutputStream(channels=1,
                     callback=audio_callback,
                     samplerate=sample_rate,
                     blocksize=block_size):
    print("Playing... Press Ctrl+C to stop.")
    while True:
        pass