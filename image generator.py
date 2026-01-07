# ASCII Image Converter without external libraries
# Works with ASCII PPM (P3) format images

def load_ppm_ascii(filename):
    """Load an ASCII PPM (P3) image and return width, height, and pixel data."""
    try:
        with open(filename, 'r') as f:
            # Read header
            magic = f.readline().strip()
            if magic != 'P3':
                raise ValueError("Only ASCII PPM (P3) format is supported.")

            # Skip comments
            line = f.readline().strip()
            while line.startswith('#'):
                line = f.readline().strip()

            # Read width, height
            width, height = map(int, line.split())

            # Read max color value
            max_val = int(f.readline().strip())

            # Read pixel data
            pixels = []
            for line in f:
                if line.strip():
                    pixels.extend(map(int, line.split()))

            return width, height, max_val, pixels
    except FileNotFoundError:
        print("Error: File not found.")
        exit(1)
    except Exception as e:
        print(f"Error reading PPM file: {e}")
        exit(1)


def image_to_ascii(width, height, max_val, pixels):
    """Convert pixel data to ASCII art."""
    # ASCII characters from dark to light
    ascii_chars = "@%#*+=-:. "

    ascii_image = []
    for y in range(height):
        row = ""
        for x in range(width):
            idx = (y * width + x) * 3
            r, g, b = pixels[idx], pixels[idx + 1], pixels[idx + 2]
            # Convert to grayscale
            gray = int((r + g + b) / 3)
            # Map to ASCII character
            char_index = int((gray / max_val) * (len(ascii_chars) - 1))
            row += ascii_chars[char_index]
        ascii_image.append(row)
    return "\n".join(ascii_image)


if __name__ == "__main__":
    # Example: test.ppm must be in ASCII P3 format
    filename = "test.ppm"
    width, height, max_val, pixels = load_ppm_ascii(filename)
    ascii_art = image_to_ascii(width, height, max_val, pixels)

    print("\nASCII Art:\n")
    print(ascii_art)
