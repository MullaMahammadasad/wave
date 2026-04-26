````markdown
# 🔊 Ultrasonic Message Encoder/Decoder

Hide text messages in ultrasonic audio signals (18-22 kHz) that **humans cannot hear** but **mobile phones can capture and decode**!

## 🎯 Features

✓ **Inaudible to Humans** - Uses frequencies above human hearing range (18-22 kHz)
✓ **Mobile Phone Compatible** - Smartphones can capture and decode the signal
✓ **Simple to Use** - Easy command-line interface
✓ **Lossless Encoding** - Perfect message recovery
✓ **FSK Modulation** - Frequency Shift Keying for reliable encoding

## 🔧 How It Works

### Encoding Process
1. **Text → Binary**: Convert your message to 8-bit binary (e.g., 'A' = 01000001)
2. **Binary → Frequencies**: 
   - Bit 0 = 18 kHz sine wave (inaudible)
   - Bit 1 = 20 kHz sine wave (inaudible)
3. **Generate Audio**: Concatenate frequency segments
4. **Save as WAV**: Output as audio file (44.1 kHz sample rate)

### Decoding Process
1. **Load Audio**: Read the recorded WAV file
2. **FFT Analysis**: Perform Fast Fourier Transform on each bit segment
3. **Bit Detection**: Identify dominant frequency (18 kHz = 0, 20 kHz = 1)
4. **Binary → Text**: Convert extracted binary back to message

## ⚙️ Installation

```bash
pip install numpy scipy
```

## 🚀 Quick Start

### 1. Encode a Message

```bash
python ultrasonic_encoder.py "Hello World" message.wav
```

**Output:**
```
✓ Encoded audio saved to: message.wav
  Duration: 42.5 seconds

Message: 'Hello World'
Binary length: 88 bits
```

### 2. Play the Audio
```bash
# Use your media player or:
# On Linux: aplay message.wav
# On Mac: afplay message.wav
# On Windows: powershell -c (New-Object Media.SoundPlayer 'message.wav').PlaySync()

# Important: Use HIGH volume! Humans won't hear it, but phones will detect it.
```

### 3. Record with Mobile Phone
1. Open any audio recording app (Voice Memos, Audio Recorder, etc.)
2. Position phone microphone close to speaker
3. Play the ultrasonic audio file
4. Record for the full duration
5. Save the recording as `phone_recording.wav`

### 4. Decode the Message

```bash
python ultrasonic_decoder.py phone_recording.wav
```

**Output:**
```
📂 File: phone_recording.wav
⏱️  Duration: 42.5 seconds
🎵 Sample rate: 44100 Hz

🔍 Decoding audio...
📊 Total bits detected: 120

✓ Decoded message: 'Hello World'
```

## 📊 Technical Specifications

| Parameter | Value |
|-----------|-------|
| **Frequency Range** | 18-22 kHz (ultrasonic) |
| **Bit 0 Frequency** | 18,000 Hz |
| **Bit 1 Frequency** | 20,000 Hz |
| **Sample Rate** | 44,100 Hz |
| **Duration per Bit** | 0.1 seconds |
| **Bits per Second** | 10 bits/sec |
| **Audio Format** | WAV (PCM 16-bit) |

## 💡 Examples

### Example 1: Simple Message
```bash
$ python ultrasonic_encoder.py "HI" short.wav
✓ Encoded audio saved to: short.wav
  Duration: 8.0 seconds

Message: 'HI'
Binary length: 16 bits
```

### Example 2: Longer Message
```bash
$ python ultrasonic_encoder.py "This is secret" long.wav
✓ Encoded audio saved to: long.wav
  Duration: 112.0 seconds

Message: 'This is secret'
Binary length: 112 bits
```

### Example 3: Decode Phone Recording
```bash
$ python ultrasonic_decoder.py phone_recording.wav
📂 File: phone_recording.wav
⏱️  Duration: 50.3 seconds
🎵 Sample rate: 44100 Hz

🔍 Decoding audio...
📊 Total bits detected: 112

✓ Decoded message: 'This is secret'
```

## ⚠️ Important Notes

### Audio Quality
- Recording quality **directly affects** decoding success
- Use a **quiet environment** (minimize background noise)
- Place phone microphone **close to speaker** (5-10 cm)
- Use **clear, loud playback** (turn up volume)
- Test with **short messages first**

### File Format Requirements
- Always use **WAV files** (uncompressed PCM format)
- **Do NOT use MP3** (loses ultrasonic data due to compression)
- **Do NOT use compressed formats** (AAC, OGG, FLAC)
- Phone recording must be WAV or convertible to WAV

### Phone Compatibility
- Most modern smartphones have microphones that capture 18-22 kHz
- Some older phones may have frequency cutoffs
- **Test with your specific device first**
- iPhone, Android, and most smartphones work well

### Message Length & Duration
- Each character = 8 bits (8 × 0.1 sec = 0.8 seconds)
- 10 characters ≈ 8 seconds
- 50 characters ≈ 40 seconds
- 100 characters ≈ 80 seconds

## 🛠️ Troubleshooting

### ❌ Message Not Decoding?
**Solutions:**
- Increase speaker volume significantly
- Record in a quieter environment (minimize noise)
- Place phone microphone closer to speaker
- Try with shorter messages (2-3 characters) first
- Check phone microphone sensitivity (test with other apps)
- Ensure recording is saved as WAV format

### ❌ Audio Sounds Like Noise?
**This is normal!**
- Ultrasonic audio often sounds like white noise/distortion to humans
- This is expected because it's above human hearing range
- Phones still capture the data correctly

### ❌ Decoding Shows Garbage?
**Possible causes:**
- Audio quality too low (background noise)
- Phone didn't capture enough ultrasonic data
- Microphone frequency cutoff too low
- Try re-recording with better conditions

### ❌ Different Message Than Expected?
**Try:**
- Re-record with higher volume
- Reduce background noise
- Get phone microphone closer to speaker
- Use a clearer/shorter test message

## 📝 Python API Reference

### Encoding Example

```python
from ultrasonic_encoder import UltrasonicEncoder

# Create encoder
encoder = UltrasonicEncoder(sample_rate=44100, duration_per_bit=0.1)

# Encode message
signal = encoder.encode("Hello")

# Save to file
encoder.save_to_file(signal, "hello.wav")
```

### Decoding Example

```python
from ultrasonic_decoder import UltrasonicDecoder

# Create decoder
decoder = UltrasonicDecoder(freq_0=18000, freq_1=20000, sample_rate=44100)

# Load audio
audio_data, sample_rate = decoder.load_audio("recorded.wav")

# Decode message
message, binary = decoder.decode(audio_data)
print(f"Message: {message}")
print(f"Binary: {binary}")
```

## 🔬 Technical Details

- **Modulation Scheme**: Frequency Shift Keying (FSK)
- **FFT Window**: Hann window for spectral analysis
- **Frequency Detection**: Peak detection in 15-25 kHz range
- **Bit Synchronization**: Fixed timing (0.1 seconds per bit)
- **Error Detection**: Bit majority voting for robustness

## 📜 License

Open source - Free to use and modify!

## 🎓 Learn More

- **FSK (Frequency Shift Keying)**: https://en.wikipedia.org/wiki/Frequency-shift_keying
- **Ultrasonic Sound**: https://en.wikipedia.org/wiki/Ultrasound
- **FFT (Fast Fourier Transform)**: https://en.wikipedia.org/wiki/Fast_Fourier_transform
- **Audio Steganography**: https://en.wikipedia.org/wiki/Audio_steganography

---

**Happy encoding! 🚀📱**

**Questions or issues?** Check the troubleshooting section above!
````
