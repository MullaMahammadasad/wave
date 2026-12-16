"""
Ultrasonic Message Decoder
Decodes printable ASCII text from 20-22 kHz FSK audio recordings.
"""

import numpy as np
from scipy.io import wavfile
import sys

class UltrasonicDecoder:
    def __init__(self, freq_0=20000, freq_1=22000, sample_rate=44100):
        """
        Initialize the decoder
        
        Args:
            freq_0: Frequency representing bit 0 (Hz) - inaudible
            freq_1: Frequency representing bit 1 (Hz) - inaudible
            sample_rate: Audio sample rate (Hz)
        """
        self.freq_0 = freq_0
        self.freq_1 = freq_1
        self.sample_rate = sample_rate
        self.duration_per_bit = 0.1
        
    def load_audio(self, filename):
        """Load audio file"""
        try:
            sample_rate, audio_data = wavfile.read(filename)
            self.sample_rate = sample_rate
            
            # Convert stereo to mono if needed
            if len(audio_data.shape) > 1:
                audio_data = np.mean(audio_data, axis=1)
            
            # Normalize audio
            audio_data = audio_data.astype(np.float32) / 32768.0
            
            return audio_data, sample_rate
        except Exception as e:
            print(f"Error loading audio: {e}")
            sys.exit(1)
    
    def detect_frequency(self, audio_chunk):
        """Detect dominant frequency in audio chunk"""
        # Apply Hann window (using numpy instead of scipy.signal)
        window = np.hanning(len(audio_chunk))
        windowed = audio_chunk * window
        
        # Compute FFT
        fft = np.abs(np.fft.fft(windowed))
        freqs = np.fft.fftfreq(len(audio_chunk), 1/self.sample_rate)
        
        # Focus on ultrasonic range (18-24 kHz)
        mask = (freqs > 18000) & (freqs < 24000)
        fft_filtered = fft * mask
        
        # Find peak frequency
        peak_idx = np.argmax(fft_filtered)
        peak_freq = abs(freqs[peak_idx])
        
        return peak_freq
    
    def binary_to_text(self, binary):
        """Convert binary string to text"""
        # Skip header (4 bytes = 32 bits)
        binary = binary[32:]
        
        text = ''
        i = 0
        while i + 8 <= len(binary):
            byte = binary[i:i+8]
            if len(byte) == 8:
                try:
                    char_code = int(byte, 2)
                    # Only add printable ASCII characters
                    if 32 <= char_code <= 126:
                        text += chr(char_code)
                except:
                    pass
            i += 8
        
        # Handle last partial byte if it's at least 4 bits
        if len(binary) % 8 > 4:
            remaining_bits = binary[i:]
            # Pad with zeros to make 8 bits
            padded_byte = remaining_bits.ljust(8, '0')
            try:
                char_code = int(padded_byte, 2)
                if 32 <= char_code <= 126:
                    text += chr(char_code)
            except:
                pass
        
        return text
    
    def decode(self, audio_data):
        """Decode audio to extract message"""
        bits_per_sample = int(self.sample_rate * self.duration_per_bit)
        binary = ''
        
        print("🔍 Decoding audio...")
        
        for i in range(0, len(audio_data) - bits_per_sample + 1, bits_per_sample):
            chunk = audio_data[i:i + bits_per_sample]
            
            if len(chunk) < bits_per_sample:
                break
            
            peak_freq = self.detect_frequency(chunk)
            
            # Determine if bit is 0 or 1 based on frequency
            dist_to_0 = abs(peak_freq - self.freq_0)
            dist_to_1 = abs(peak_freq - self.freq_1)
            
            bit = '0' if dist_to_0 < dist_to_1 else '1'
            binary += bit
        
        print(f"📊 Total bits detected: {len(binary)}")
        
        # Extract message
        message = self.binary_to_text(binary)
        
        return message, binary


def main():
    if len(sys.argv) < 2:
        print("Usage: python ultrasonic_decoder.py <audio_file>")
        print("Example: python ultrasonic_decoder.py recorded_audio.wav")
        sys.exit(1)
    
    audio_file = sys.argv[1]
    
    decoder = UltrasonicDecoder()
    audio_data, sample_rate = decoder.load_audio(audio_file)
    
    print(f"📂 File: {audio_file}")
    print(f"⏱️  Duration: {len(audio_data) / sample_rate:.2f} seconds")
    print(f"🎵 Sample rate: {sample_rate} Hz")
    print(f"🔊 Frequency range: 20-22 kHz (completely inaudible to humans)\n")
    
    message, binary = decoder.decode(audio_data)
    
    if message:
        print(f"\n✓ Decoded message: '{message}'")
    else:
        print("\n✗ No message could be decoded")
        print(f"Binary data (first 256 bits): {binary[:256]}")


if __name__ == "__main__":
    main()
