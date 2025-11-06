# Quick Start Guide

Get your audiobook MVP running in 3 minutes!

## Prerequisites

Make sure you have Python 3.7+ installed:
```bash
python --version
```

## Installation Steps

### On Linux (Ubuntu/Debian)

```bash
# Step 1: Install the TTS engine
sudo apt-get update
sudo apt-get install espeak

# Step 2: Install Python dependencies
cd audiobook-mvp
pip install -r requirements.txt

# Step 3: Run the demo!
python text_to_audio.py sample.txt
```

### On macOS

```bash
# Step 1: macOS already has TTS built-in, no installation needed!

# Step 2: Install Python dependencies
cd audiobook-mvp
pip install -r requirements.txt

# Step 3: Run the demo!
python text_to_audio.py sample.txt
```

### On Windows

```bash
# Step 1: Windows already has TTS built-in (SAPI5)

# Step 2: Install Python dependencies
cd audiobook-mvp
pip install -r requirements.txt

# Step 3: Run the demo!
python text_to_audio.py sample.txt
```

## What You'll Get

After running the script, you'll have:
- `output_audiobook.wav` - Your generated audiobook file!

## Playing Your Audiobook

### Linux
```bash
aplay output_audiobook.wav
# or
mpv output_audiobook.wav
```

### macOS
```bash
afplay output_audiobook.wav
```

### Windows
```bash
# Double-click the file, or:
start output_audiobook.wav
```

## Next Steps

### Convert Your Own Text

1. Create a text file with your content:
```bash
echo "Your custom paragraph here." > mytext.txt
```

2. Convert it:
```bash
python text_to_audio.py mytext.txt myaudiobook.wav
```

### Customize the Voice

Edit `text_to_audio.py` and modify the `TextToAudio` initialization:

```python
# Slower speech
converter = TextToAudio(rate=120)

# Faster speech
converter = TextToAudio(rate=200)

# Quieter volume
converter = TextToAudio(volume=0.7)
```

## Troubleshooting

### "No module named 'pyttsx3'"
Run: `pip install -r requirements.txt`

### "libespeak.so.1: cannot open shared object file" (Linux)
Run: `sudo apt-get install espeak`

### "No TTS engine available"
Make sure you've installed the TTS engine for your platform (see Installation Steps above)

## What's Next?

This MVP demonstrates the core concept. Future enhancements could include:
- Support for EPUB, PDF, and other ebook formats
- Chapter detection and splitting
- Multiple voice options
- Progress bars for long texts
- Batch processing multiple files

Happy listening!
