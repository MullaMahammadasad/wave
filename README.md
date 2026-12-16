# Ultrasonic FSK Message Encoder/Decoder

A small Python experiment that encodes printable ASCII text as binary frequency-shift keying (FSK) audio and decodes WAV recordings. It is intended for learning and controlled testing, not as a dependable communication or security system.

## What it does

- Encodes each character as 8 bits.
- Represents `0` with a 20 kHz tone and `1` with a 22 kHz tone.
- Adds a fixed 32-bit zero header before the message.
- Writes mono, 16-bit PCM WAV files.
- Decodes audio in fixed 0.1-second bit windows using an FFT.

The default sample rate is 44.1 kHz. The 22 kHz tone is close to its Nyquist limit, so playback, recording, and resampling can make decoding unreliable. Audibility and microphone/speaker response vary by person and device; this project does not guarantee inaudibility or phone compatibility.

This encoding is not encryption or authentication. Do not use it to protect sensitive information.

## Requirements

- Python 3.9 or later
- NumPy
- SciPy

Install the dependencies:

```bash
python -m pip install numpy scipy
```

## Command-line usage

Encode a message:

```bash
python ultrasonic_encoder.py "Hello World" message.wav
```

Decode a WAV file:

```bash
python ultrasonic_decoder.py message.wav
```

The supported message characters are printable ASCII (`0x20` through `0x7e`). The decoder expects the generated fixed-rate format; it is not a general-purpose audio decoder. Recordings made through real speakers and microphones may not decode correctly.

## Python usage

```python
from ultrasonic_encoder import UltrasonicEncoder
from ultrasonic_decoder import UltrasonicDecoder

encoder = UltrasonicEncoder()
signal = encoder.encode("Hello")
encoder.save_to_file(signal, "message.wav")

decoder = UltrasonicDecoder()
audio, sample_rate = decoder.load_audio("message.wav")
message, bits = decoder.decode(audio)
print(message)
```

`load_audio` reads the WAV sample rate and uses it when decoding. `decode` returns the decoded message and the detected bit string, including the 32-bit header.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Known limitations

- Fixed 0.1-second bit timing; there is no clock recovery or framing synchronization, so decoding assumes the recording starts at the first bit.
- No checksum, error correction, or integrity validation.
- The decoder discards non-printable decoded bytes.
- Hardware frequency response, room noise, recording gain, and audio processing can cause errors.
- The 22 kHz tone is close to the Nyquist limit at the default 44.1 kHz sample rate.

## License

This project is released under the MIT License. See [`LICENSE`](LICENSE).
