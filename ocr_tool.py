import os
import argparse
import pytesseract
from PIL import Image
from tqdm import tqdm

def setup_tesseract(tesseract_path):
    """Configures the path to the Tesseract executable."""
    if tesseract_path:
        pytesseract.pytesseract.tesseract_cmd = tesseract_path

def ocr_images_in_folder(folder_path, output_file):
    """
    Reads all images in folder_path, extracts text using Tesseract,
    and writes the formatted results to output_file.
    """
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' not found.")
        return

    # Supported image extensions
    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp')
    images = [f for f in os.listdir(folder_path) if f.lower().endswith(valid_extensions)]
    
    if not images:
        print(f"No images found in '{folder_path}'.")
        return

    print(f"Processing {len(images)} images from '{folder_path}'...")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for image_name in tqdm(images):
            image_path = os.path.join(folder_path, image_name)
            try:
                # Open image and extract text
                img = Image.open(image_path)
                text = pytesseract.image_to_string(img)
                
                # Format the extracted text
                f.write(f"## {image_name}\n")
                # Write extracted content
                f.write(text.strip() + "\n\n")
                f.flush()
            except Exception as e:
                print(f"\nError processing {image_name}: {e}")

    print(f"\nSuccess! Extracted content saved to '{output_file}'.")

def main():
    parser = argparse.ArgumentParser(description="A CLI tool to perform OCR on a folder of images and save results to Markdown.")
    
    parser.add_argument("-i", "--input", default="img", help="Path to the folder containing images (default: 'img')")
    parser.add_argument("-o", "--output", default="output.md", help="Path to the output Markdown file (default: 'output.md')")
    parser.add_argument("-t", "--tesseract", help="Path to the Tesseract OCR executable (e.g., 'C:\\Program Files\\Tesseract-OCR\\tesseract.exe')")

    args = parser.parse_args()

    setup_tesseract(args.tesseract)
    ocr_images_in_folder(args.input, args.output)

if __name__ == "__main__":
    main()
