# Audiobook MVP - Text to Audio Converter

A simple MVP for converting text paragraphs into audiobooks using text-to-speech technology.

## Features

- Convert English text to audio (WAV format)
- Uses pyttsx3 for offline text-to-speech
- Simple command-line interface
- No GPU required - runs on any system
- Completely offline - no internet required
- Free and open source

## Installation

1. Make sure you have Python 3.7 or higher installed

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Convert the sample text:
```bash
python text_to_audio.py
```

This will create `output_audiobook.wav` with the default sample text.

### Convert a custom text file:
```bash
python text_to_audio.py sample.txt
```

### Specify custom output filename:
```bash
python text_to_audio.py sample.txt my_audiobook.wav
```

### Convert any text file:
```bash
python text_to_audio.py path/to/your/text.txt output.wav
```

## Example

```bash
# Install dependencies (requires espeak on Linux)
sudo apt-get install espeak
pip install -r requirements.txt

# Run with the included sample
python text_to_audio.py sample.txt

# Play the output (on Linux)
aplay output_audiobook.wav
```

## Technical Details

- Uses `pyttsx3` library for offline text-to-speech
- Outputs WAV format for maximum compatibility
- Completely offline - no internet required
- No API keys or cloud services required
- Uses system TTS engines (espeak on Linux, SAPI5 on Windows, NSSpeechSynthesizer on macOS)

## Future Enhancements

Potential features for future versions:
- Support for ebook formats (EPUB, PDF, MOBI)
- Automatic chapter detection and splitting
- Multiple language support
- Voice selection UI
- Batch processing
- Progress indicators for long texts
- Custom voice cloning

## Requirements

- Python 3.7+
- System TTS engine:
  - Linux: espeak (`sudo apt-get install espeak`)
  - Windows: Built-in SAPI5
  - macOS: Built-in NSSpeechSynthesizer
- No internet connection required

## License

MIT License - Feel free to use and modify
