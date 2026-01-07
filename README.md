Simple Python ASCII Image Converter

A lightweight, dependency-free Python script that converts PPM (P3) images into high-quality ASCII art. This project is designed for educational purposes and for users who want a portable solution without installing external libraries like Pillow or OpenCV.

🚀 Features

Zero Dependencies: Runs on standard Python 3.x with no pip install required.

Pure Math Conversion: Uses the average luminosity method for grayscale conversion.

Custom Mapping: Maps 256-color values to a 10-level ASCII density scale.

Lightweight: Designed to handle the text-based PPM (P3) format.

🛠️ How it Works

The script reads a Portable PixelMap (PPM) file in its ASCII (P3) encoding. It parses the RGB values for every pixel, calculates the average brightness, and maps that brightness to a specific character:
@ % # * + = - : . [space]

@ represents the darkest pixels.

[space] represents the lightest pixels.

📋 Requirements

Python 3.6+

An image in PPM P3 (ASCII) format.

📖 Usage

1. Prepare your image

Most standard images (JPG, PNG) are binary. You must convert them to the P3 (ASCII) PPM format first.

Using GIMP:

Open your image.

Go to File > Export As.

Select .ppm as the extension.

In the export settings, choose Data formatting: ASCII.

Using ImageMagick:

convert input.jpg -compress none -resize 100x test.ppm


2. Run the Converter

Place your test.ppm file in the same directory as the script and run:

python main.py


💡 Pro-Tips for Best Results

Resize First: Standard terminal fonts are small. For the best "image" look, resize your source image to a width of around 80–120 pixels before converting it to PPM.

Aspect Ratio: Because terminal characters are taller than they are wide, your ASCII art might look vertically stretched. To fix this, you can pre-squash your image vertically by about 50% during conversion.

Contrast: High-contrast images (black and white or bold colors) produce the most recognizable ASCII results.

⚖️ License

This project is open-source and available under the MIT License.
