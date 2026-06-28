# QR Generator

A small Python command-line tool that generates QR code PNG images from URLs or plain text.

## Features

- Runs from a single `qr` command
- Encodes URLs or any text payload
- Creates readable default filenames
- Supports custom output paths, QR size, and border width

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) for local development and installation

## Installation

Clone the repository and install it as a command-line tool:

```bash
git clone https://github.com/andre-carbajal/QrGenerator.git
cd QrGenerator
uv tool install .
```

After installation, the command is available as:

```bash
qr --help
```

For local development without installing globally, use:

```bash
uv run qr --help
```

## Usage

Generate a QR code in the current working directory with an automatically generated filename:

```bash
qr "https://github.com/andre-carbajal/QrGenerator"
```

Example output:

```text
QR code saved to /path/where/you/ran/the/command/qr_github.com_andre-carbajal_QrGenerator.png
```

Choose a custom output file, including an absolute path:

```bash
qr "https://example.com" --output /tmp/example.png
```

Adjust the QR image size and border:

```bash
qr "Hello from QR Generator" --size 12 --border 2 --output hello.png
```

## Dependency Note

This project uses `segno` for QR generation so the installed `qr` command belongs to this package and does not conflict with third-party CLI entry points.

## Development

Install dependencies in the project environment:

```bash
uv sync
```

Run the CLI locally:

```bash
uv run qr "https://example.com"
```

Build the package:

```bash
uv build
```

## Project Structure

```text
qrgenerator/
├── __init__.py
└── cli.py          # CLI entry point and QR generation logic
pyproject.toml      # Package metadata, dependencies, and qr console command
uv.lock             # Locked dependency versions
README.md           # Project documentation
```

## License

No license file is currently included. Add one before distributing this project publicly.
