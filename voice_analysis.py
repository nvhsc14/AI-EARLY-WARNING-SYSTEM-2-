import sounddevice as sd
import numpy as np

def record_voice(duration=3, fs=44100):
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    return recording

def calculate_stress(audio):
    energy = np.mean(audio**2)
    stress_level = min(energy * 10, 1)
    return stress_level