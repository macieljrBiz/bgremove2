#!/usr/bin/env python3
"""
Simple Background Removal Script

This script removes the background from an image using the rembg library.
Usage: python remove_bg.py <input_image_path> [output_image_path]
"""

import sys
import os
from pathlib import Path
from rembg import remove
from PIL import Image


def remove_background(input_path: str, output_path: str = None) -> bool:
    """
    Remove background from an image.
    
    Args:
        input_path (str): Path to the input image
        output_path (str, optional): Path for the output image. 
                                   If not provided, will use input filename with '_no_bg' suffix
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Validate input file exists
        if not os.path.exists(input_path):
            print(f"Error: Input file '{input_path}' does not exist.")
            return False
        
        # Generate output path if not provided
        if output_path is None:
            input_file = Path(input_path)
            output_path = input_file.parent / f"{input_file.stem}_no_bg.png"
        
        # Read input image
        print(f"Processing image: {input_path}")
        with open(input_path, 'rb') as input_file:
            input_data = input_file.read()
        
        # Remove background
        print("Removing background...")
        output_data = remove(input_data)
        
        # Save output image
        with open(output_path, 'wb') as output_file:
            output_file.write(output_data)
        
        print(f"Background removed successfully! Output saved to: {output_path}")
        return True
        
    except ImportError:
        print("Error: rembg library not found. Please install it using: pip install rembg")
        return False
    except Exception as e:
        print(f"Error processing image: {str(e)}")
        return False


def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) < 2:
        print("Usage: python remove_bg.py <input_image_path> [output_image_path]")
        print("Example: python remove_bg.py photo.jpg")
        print("Example: python remove_bg.py photo.jpg output_no_bg.png")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    success = remove_background(input_path, output_path)
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()