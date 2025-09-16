# Background Removal Script

A simple Python script to remove backgrounds from images using AI-powered background removal.

## Features

- Remove background from any image format (JPG, PNG, etc.)
- Automatic output filename generation
- Custom output path support
- Error handling and validation

## Installation

1. **Clone or download this repository**
2. **Create a virtual environment (recommended):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

### Basic usage (automatic output filename):
```powershell
python remove_bg.py input_image.jpg
```
This will create a file named `input_image_no_bg.png` in the same directory.

### Custom output filename:
```powershell
python remove_bg.py input_image.jpg my_output.png
```

### Examples:
```powershell
# Remove background from a photo
python remove_bg.py photo.jpg

# Specify custom output name
python remove_bg.py portrait.png clean_portrait.png

# Process an image from a different directory
python remove_bg.py "C:\Users\username\Pictures\image.jpg"
```

## Supported Image Formats

- **Input:** JPG, JPEG, PNG, BMP, TIFF, WebP
- **Output:** PNG (with transparency)

## Requirements

- Python 3.7 or higher
- Dependencies listed in `requirements.txt`:
  - `rembg`: AI-powered background removal
  - `Pillow`: Image processing
  - `onnxruntime`: Machine learning runtime

## How it Works

The script uses the `rembg` library, which employs deep learning models to automatically detect and remove backgrounds from images. The output is saved as a PNG file with a transparent background.

## Troubleshooting

### Import Errors
If you see import errors, make sure you've installed the dependencies:
```powershell
pip install -r requirements.txt
```

### Performance
The first run might be slower as the AI model needs to be downloaded. Subsequent runs will be faster.

### Memory Usage
Processing large images may require significant memory. If you encounter memory issues, try resizing your image first.

## License

This project is open source and available under the MIT License.