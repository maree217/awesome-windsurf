#!/usr/bin/env python3
"""
Simple MVP Text-to-Audio Converter
Converts a text paragraph to an audiobook using pyttsx3 (offline TTS)
"""

import pyttsx3
import sys
from pathlib import Path


class TextToAudio:
    """Simple text to audio converter using offline TTS"""

    def __init__(self, rate=150, volume=1.0):
        """
        Initialize the converter

        Args:
            rate: Speech rate (default: 150 words per minute)
            volume: Volume level 0.0-1.0 (default: 1.0)
        """
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)

        # Get available voices
        voices = self.engine.getProperty('voices')
        # Use first English voice if available
        for voice in voices:
            if 'english' in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break

    def convert(self, text, output_file):
        """
        Convert text to audio file

        Args:
            text: Text string to convert
            output_file: Path to save the audio file
        """
        print(f"Converting text to audio...")
        print(f"Output: {output_file}")
        print(f"Text length: {len(text)} characters")

        # Convert to WAV first (pyttsx3 native format)
        temp_file = output_file.replace('.mp3', '.wav') if output_file.endswith('.mp3') else output_file

        self.engine.save_to_file(text, temp_file)
        self.engine.runAndWait()

        print(f"✓ Audio file created: {temp_file}")

        return temp_file


def main():
    """Main function to run the converter"""

    # Default sample paragraph
    sample_text = """
    Welcome to the audiobook converter MVP. This is a simple demonstration
    of converting text to speech. The system can take any English paragraph
    and transform it into an audio file that you can listen to. This MVP
    focuses on simplicity and getting the core functionality working first.
    """

    # Check if input file is provided
    if len(sys.argv) > 1:
        input_file = Path(sys.argv[1])
        if input_file.exists():
            print(f"Reading text from: {input_file}")
            with open(input_file, 'r', encoding='utf-8') as f:
                sample_text = f.read()
        else:
            print(f"File not found: {input_file}")
            print("Using default sample text instead.")
    else:
        print("No input file provided. Using default sample text.")

    # Set output file name
    output_file = sys.argv[2] if len(sys.argv) > 2 else "output_audiobook.wav"

    # Create converter and convert text
    try:
        converter = TextToAudio()
        result_file = converter.convert(sample_text.strip(), output_file)

        print("\n✓ Conversion complete!")
        print(f"You can now play: {result_file}")
    except Exception as e:
        print(f"\n✗ Error during conversion: {e}")
        print("\nMake sure you have the required TTS engine installed:")
        print("  Linux: sudo apt-get install espeak")
        print("  Windows: Built-in SAPI5")
        print("  macOS: Built-in NSSpeechSynthesizer")
        sys.exit(1)


if __name__ == "__main__":
    main()
