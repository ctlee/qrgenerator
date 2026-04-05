# qrgenerator 

Generating QR codes that are both standards-compliant and editable in vector design tools is surprisingly difficult: most generators flatten output into rigid paths, merge shapes, or export in ways that are hard to tweak in tools like Illustrator. 
**qrgenerator** is a convenience wrapper around `segno` and `cairosvg` to generate `.pdf` QR codes with the various layers preserved.

## Installation

Clone the repository and use pixi to install it globally.

```sh
pixi global install --path ./qrgenerator
```

You might also be able to build it using `pipx` but this is not tested.

## Usage

```
qrgenerate [OPTIONS] url
```

| Argument | Description |
|---|---|
| `url` | URL to encode into the QR code (required) |
| `-o`, `--output` | Output PDF filename (default: `qr.pdf`) |

**Example:**

```sh
qrgenerate https://example.com -o my_code.pdf
```
