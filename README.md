# QRGenerator

A simple terminal-based QR code generator built with Python.

## Features

- Generate QR codes from text or URLs.
- Save QR codes as PNG images.
- Choose custom output filenames.
- Customize QR code box size.
- Customize QR code border size.
- Prevent overwriting existing files.
- Validate user input.

## Requirements

- Python 3
- qrcode
- Pillow

## Installation

Clone the repository:

```bash
git clone https://github.com/Nojus1225/QRGenerator.git
cd QRGenerator
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Follow the terminal prompts to:

1. Enter text or a URL.
2. Choose an output filename.
3. Set the QR code box size.
4. Set the QR code border size.

Generated QR codes are saved in the `output/` directory.

## Project Structure

```text
QRGenerator/
├── output/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## License

MIT
