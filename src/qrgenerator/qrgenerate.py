import argparse
import sys
from io import BytesIO
from pathlib import Path

import cairosvg
import segno


def build_qr(url: str):
    try:
        return segno.make(url, version=3, micro=False)
    except segno.DataOverflowError:
        return segno.make(url, version=4, micro=False)


def write_qr_pdf(url: str, output_filename: str) -> None:
    qr = build_qr(url)
    output_path = Path(output_filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    svg_buffer = BytesIO()
    qr.save(
        svg_buffer,
        kind="svg",
        scale=5,
        border=0,
        dark="333333",
        finder_dark="191919",
        alignment_dark="C4922C",
    )

    cairosvg.svg2pdf(
        bytestring=svg_buffer.getvalue(),
        write_to=str(output_path),
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a QR code PDF from a URL.",
    )
    parser.add_argument("url", help="URL to encode into the QR code")
    parser.add_argument(
        "-o",
        "--output",
        default="qr.pdf",
        help="Output PDF filename (default: qr.pdf)",
    )
    
    if len(sys.argv) == 1:
        parser.print_help()
        return
    
    args = parser.parse_args()

    write_qr_pdf(args.url, args.output)


if __name__ == "__main__":
    main()
