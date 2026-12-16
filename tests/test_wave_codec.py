import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from ultrasonic_decoder import UltrasonicDecoder
from ultrasonic_encoder import UltrasonicEncoder


class WaveCodecTests(unittest.TestCase):
    def decode(self, decoder, audio):
        with contextlib.redirect_stdout(io.StringIO()):
            return decoder.decode(audio)

    def test_round_trip_returns_every_encoded_bit(self):
        message = "HI"
        audio = UltrasonicEncoder().encode(message)

        decoded, bits = self.decode(UltrasonicDecoder(), audio)

        self.assertEqual(decoded, message)
        self.assertEqual(len(bits), 32 + 8 * len(message))

    def test_empty_message_round_trips_as_header_only(self):
        audio = UltrasonicEncoder().encode("")

        decoded, bits = self.decode(UltrasonicDecoder(), audio)

        self.assertEqual(decoded, "")
        self.assertEqual(len(bits), 32)

    def test_encoder_rejects_non_printable_or_non_ascii_text(self):
        encoder = UltrasonicEncoder()

        for message in ("hello\n", "café"):
            with self.subTest(message=message):
                with self.assertRaises(ValueError):
                    encoder.encode(message)

    def test_wav_round_trip_uses_file_sample_rate(self):
        message = "Sample rate"
        encoder = UltrasonicEncoder(sample_rate=48000)
        audio = encoder.encode(message)

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "message.wav"
            encoder.save_to_file(audio, path)
            decoder = UltrasonicDecoder()
            loaded_audio, sample_rate = decoder.load_audio(path)

        decoded, bits = self.decode(decoder, loaded_audio)

        self.assertEqual(sample_rate, 48000)
        self.assertEqual(decoded, message)
        self.assertEqual(len(bits), 32 + 8 * len(message))


if __name__ == "__main__":
    unittest.main()
