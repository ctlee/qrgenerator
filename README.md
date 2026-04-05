# qrgenerator 

Generating QR codes that are both standards-compliant and editable in vector design tools is surprisingly difficult: most generators flatten output into rigid paths, merge shapes, or export in ways that are hard to tweak in tools like Illustrator. 
**qrgenerator** is a convenience wrapper around `segno` and `cairosvg` to generate `.pdf` QR codes with the various layers preserved.

## Installation

**pixi** (recommended):

```sh
pixi global install --channel conda-forge 'git+https://github.com/ctlee/qrgenerator'
```

**uv**:

```sh
uv tool install 'git+https://github.com/ctlee/qrgenerator'
```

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
