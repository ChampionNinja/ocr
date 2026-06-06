# Multi-Image OCR to Markdown Tool

A lightweight Python-based CLI tool to batch process images containing text (such as quiz questions and options) and extract them into a clean, structured Markdown file.

## Features

- **Batch Processing:** Iterates through all images in a specified directory.
- **Markdown Output:** Automatically formats results into a structured `.md` file.
- **Customizable:** Easily specify input folders, output filenames, and Tesseract paths via CLI arguments.
- **Progress Tracking:** Uses `tqdm` for real-time status updates during long processing tasks.

## Prerequisites

1.  **Python 3.x:** Ensure you have Python installed.
2.  **Tesseract OCR Engine:** This tool is a wrapper for the open-source Tesseract engine.
    - **Windows:** Download the installer from [UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki).
    - **macOS:** Install via Homebrew: `brew install tesseract`.
    - **Linux:** Install via your package manager: `sudo apt install tesseract-ocr`.

## Installation

1.  Clone this repository or download the script.
2.  Install the required Python dependencies:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the script from your terminal. By default, it looks for an `img` folder and outputs to `output.md`.

### Basic Usage

```bash
python ocr_tool.py
```

### Advanced Usage

You can override the defaults using command-line arguments:

```bash
python ocr_tool.py -i my_images_folder -o results.md -t "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### Arguments

| Argument | Long Form | Description | Default |
| :--- | :--- | :--- | :--- |
| `-i` | `--input` | Path to the folder containing images. | `img` |
| `-o` | `--output` | Path to the output Markdown file. | `output.md` |
| `-t` | `--tesseract` | Path to the Tesseract executable (if not in PATH). | `None` |

## License

MIT License - feel free to use and modify for your own projects.
