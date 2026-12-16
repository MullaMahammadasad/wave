"""
Ultrasonic Message Encoder
Encodes printable ASCII text as 20-22 kHz FSK audio.
"""

import numpy as np
from scipy.io import wavfile
from scipy import signal as sp_signal
import sys

class UltrasonicEncoder:
    def __init__(self, sample_rate=44100, duration_per_bit=0.1):
        """
        Initialize the encoder
        
        Args:
            sample_rate: Audio sample rate (44100 Hz is standard)
            duration_per_bit: Duration of each bit in seconds
        """
        self.sample_rate = sample_rate
        self.duration_per_bit = duration_per_bit
        # Frequencies well above human hearing (20-22 kHz)
        self.freq_0 = 20000  # Frequency for bit 0 (Hz) - inaudible
        self.freq_1 = 22000  # Frequency for bit 1 (Hz) - inaudible
        
    def text_to_binary(self, text):
        """Convert printable ASCII text to an 8-bit-per-character binary string."""
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if any(not 32 <= ord(char) <= 126 for char in text):
            raise ValueError("text must contain printable ASCII characters only")
        return ''.join(format(ord(char), '08b') for char in text)
    
    def generate_sine_wave(self, frequency, duration):
        """Generate a sine wave at given frequency"""
        t = np.linspace(0, duration, int(self.sample_rate * duration), False)
        wave = np.sin(2 * np.pi * frequency * t)
        return wave.astype(np.float32)
    
    def apply_high_pass_filter(self, signal):
        """Apply high-pass filter to remove any low-frequency components"""
        # Design high-pass filter at 15 kHz to ensure no audible frequencies
        nyquist = self.sample_rate / 2
        cutoff = 15000 / nyquist  # Normalized frequency
        
        # Ensure cutoff is valid
        if cutoff >= 1.0:
            cutoff = 0.95
        
        b, a = sp_signal.butter(4, cutoff, btype='high')
        filtered_signal = sp_signal.filtfilt(b, a, signal)
        
        return filtered_signal.astype(np.float32)
    
    def encode(self, text):
        """Encode text into ultrasonic signal"""
        binary = self.text_to_binary(text)
        
        # Add header: 4 zero bytes to mark start
        header = '00000000' * 4
        binary = header + binary
        
        # Generate audio signal
        signal = np.array([], dtype=np.float32)
        
        for bit in binary:
            frequency = self.freq_1 if bit == '1' else self.freq_0
            sine_wave = self.generate_sine_wave(frequency, self.duration_per_bit)
            signal = np.concatenate([signal, sine_wave])
        
        # Apply high-pass filter to ensure complete ultrasonic purity
        signal = self.apply_high_pass_filter(signal)
        
        # Normalize to prevent clipping
        signal = signal / np.max(np.abs(signal)) * 0.9
        
        return signal
    
    def save_to_file(self, signal, filename):
        """Save signal to WAV file"""
        # Convert to 16-bit PCM
        signal_int = np.int16(signal * 32767)
        wavfile.write(filename, self.sample_rate, signal_int)
        print(f"✓ Encoded audio saved to: {filename}")
        print(f"  Duration: {len(signal) / self.sample_rate:.2f} seconds")
        print("  Frequencies: 20-22 kHz (audibility depends on listener and hardware)")


def main():
    if len(sys.argv) < 2:
        print("Usage: python ultrasonic_encoder.py <message> [output_file]")
        print("Example: python ultrasonic_encoder.py 'Hello World' output.wav")
        sys.exit(1)
    
    message = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "ultrasonic_message.wav"
    
    encoder = UltrasonicEncoder()
    signal = encoder.encode(message)
    encoder.save_to_file(signal, output_file)
    print(f"\nMessage: '{message}'")
    print(f"Binary length: {len(encoder.text_to_binary(message))} bits")
    print("\nNote: audibility and recording quality depend on the listener and hardware.")


if __name__ == "__main__":
    main()
