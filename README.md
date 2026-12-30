# Layered Typewriter Art Generator

A Python program that converts photographs into typewriter-style artwork using text characters.

The program reads an input image, converts it into grayscale, and uses different characters to represent different brightness levels. Darker areas use denser characters, while brighter areas use lighter characters.

It also supports multiple overlapping layers of text to create a detailed typewriter effect.

## Requirements

You need Python 3 and the following libraries:

- NumPy
- Pillow

Install the required libraries using:

```bash
pip install numpy pillow
```

## Usage

Run the program from the terminal:

```bash
python main.py input.jpg output.png
```

Replace `input.jpg` with the path to your photograph.

The output will be saved as `output.png`.

## Options

The program supports the following optional arguments:

| Argument | Description | Default |
|---|---|---|
| `--columns` | Number of characters across the image | 180 |
| `--font-size` | Size of the characters | 14 |
| `--layers` | Number of overlapping layers (1-4) | 4 |
| `--contrast` | Adjusts image contrast | 1.4 |
| `--font` | Font file to use | DejaVuSansMono.ttf |

## Examples

Basic conversion:

```bash
python main.py photo.jpg output.png
```

Generate artwork with fewer characters:

```bash
python main.py photo.jpg output.png --columns 120
```

Use two overlapping layers:

```bash
python main.py photo.jpg output.png --layers 2
```

Increase the character size:

```bash
python main.py photo.jpg output.png --font-size 18
```

Increase image contrast:

```bash
python main.py photo.jpg output.png --contrast 2.0
```

Combine multiple options:

```bash
python main.py photo.jpg output.png --columns 200 --font-size 16 --layers 4 --contrast 1.8
```

## How It Works

1. The program loads the input photograph.
2. The image is resized to fit the output dimensions.
3. The image is converted into grayscale.
4. Each sampled pixel is converted into a character based on its brightness.
5. Characters are drawn onto a paper-coloured background.
6. Multiple layers are placed with small offsets to create an overlapping typewriter effect.
7. The final artwork is saved as a PNG image at 300 DPI.

## Output

The result is an image made entirely from text characters, giving photographs the appearance of artwork created using a typewriter.

## Notes

- Using more columns produces more detailed artwork.
- Increasing contrast can make dark and bright areas more distinct.
- More layers create a denser overlapping effect.
- A monospaced font is recommended for consistent character spacing.
