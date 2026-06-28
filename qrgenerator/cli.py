from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import urlparse

import segno

DEFAULT_SIZE = 10
DEFAULT_BORDER = 4


def default_output_path(data: str) -> Path:
    """Build a readable, filesystem-safe PNG filename from the QR payload."""
    parsed = urlparse(data)
    source = parsed.netloc + parsed.path if parsed.netloc else data
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", source).strip("._-")
    return Path.cwd() / f"qr_{slug or 'code'}.png"


def generate_qr_code(data: str, output: Path, size: int = DEFAULT_SIZE, border: int = DEFAULT_BORDER) -> Path:
    """Generate a QR code image for the given data and save it as a PNG file."""
    qr_code = segno.make(data, error="L")
    output.parent.mkdir(parents=True, exist_ok=True)
    qr_code.save(output, kind="png", scale=size, border=border)
    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="qr",
        description="Generate a QR code PNG from text or a URL.",
    )
    parser.add_argument("data", help="Text or URL to encode in the QR code.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Output PNG path. Defaults to a safe filename derived from the input.",
    )
    parser.add_argument(
        "--size",
        type=int,
        default=DEFAULT_SIZE,
        help=f"QR box size in pixels. Default: {DEFAULT_SIZE}.",
    )
    parser.add_argument(
        "--border",
        type=int,
        default=DEFAULT_BORDER,
        help=f"Border width in boxes. Default: {DEFAULT_BORDER}.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    output = args.output or default_output_path(args.data)
    saved_path = generate_qr_code(args.data, output, size=args.size, border=args.border)
    print(f"QR code saved to {saved_path}")


if __name__ == "__main__":
    main()
