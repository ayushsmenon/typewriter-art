import argparse
import numpy as np

from PIL import (
    Image,
    ImageDraw,
    ImageFont,
    ImageOps,
    ImageEnhance
)

CHARACTERS = " .'`-:,;!|/\\()[]{}?+*#%@"

LAYER_OFFSETS = [
    (0.0, 0.0),
    (0.5, 0.0),
    (0.0, 0.5),
    (0.5, 0.5)
]

PAPER = (245, 239, 222)
INK = (30, 27, 23)


def load_font(font_path, size):
    try:
        return ImageFont.truetype(font_path, size)
    except OSError:
        try:
            return ImageFont.truetype(
                "DejaVuSansMono.ttf", size
            )
        except OSError:
            return ImageFont.load_default()


def prepare_image(path, width, height, contrast):
    image = Image.open(path).convert("RGB")

    # Preserve composition while filling the output canvas.
    image = ImageOps.fit(
        image,
        (width, height),
        method=Image.Resampling.LANCZOS
    )

    image = ImageOps.grayscale(image)
    image = ImageEnhance.Contrast(image).enhance(contrast)

    return np.asarray(image, dtype=np.float32)


def choose_character(brightness):
    # Convert brightness into ink density.
    darkness = 1.0 - brightness / 255.0

    index = int(
        darkness * (len(CHARACTERS) - 1)
    )

    index = max(
        0,
        min(index, len(CHARACTERS) - 1)
    )

    return CHARACTERS[index]


def generate_art(
    input_path,
    output_path,
    columns=180,
    font_size=14,
    layers=4,
    contrast=1.4,
    font_path="DejaVuSansMono.ttf"
):
    font = load_font(font_path, font_size)

    # Measure monospaced character dimensions.
    bbox = font.getbbox("M")
    cell_width = bbox[2] - bbox[0]
    cell_height = bbox[3] - bbox[1]

    cell_width = max(1, cell_width)
    cell_height = max(1, cell_height)

    rows = int(columns * 0.65)

    canvas_width = columns * cell_width + cell_width
    canvas_height = rows * cell_height + cell_height

    # Prepare source photograph.
    pixels = prepare_image(
        input_path,
        canvas_width,
        canvas_height,
        contrast
    )

    # Create paper background.
    canvas = Image.new(
        "RGB",
        (canvas_width, canvas_height),
        PAPER
    )

    draw = ImageDraw.Draw(canvas)

    # Select the overlapping typewriter layers.
    selected_layers = LAYER_OFFSETS[:layers]

    for offset_x, offset_y in selected_layers:

        start_x = int(offset_x * cell_width)
        start_y = int(offset_y * cell_height)

        for row in range(rows):
            for col in range(columns):

                x = start_x + col * cell_width
                y = start_y + row * cell_height

                if x + cell_width >= canvas_width:
                    continue

                if y + cell_height >= canvas_height:
                    continue

                # Sample the original image at this location.
                sample_x = min(
                    canvas_width - 1,
                    x + cell_width // 2
                )

                sample_y = min(
                    canvas_height - 1,
                    y + cell_height // 2
                )

                brightness = pixels[sample_y, sample_x]

                character = choose_character(brightness)
              
                if character == " ":
                    continue

                # Draw overlapping typewriter characters.
                draw.text(
                    (x - bbox[0], y - bbox[1]),
                    character,
                    font=font,
                    fill=INK
                )

    canvas.save(
        output_path,
        format="PNG",
        dpi=(300, 300)
    )

    print("artwork", output_path)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Image to layered typewriter artwork"
    )

    parser.add_argument("input", help="Input photograph")
    parser.add_argument(
        "output",
        nargs="?",
        default="output.png"
    )

    parser.add_argument("--columns", type=int, default=180)
    parser.add_argument("--font-size", type=int, default=14)
    parser.add_argument("--layers", type=int, choices=[1, 2, 3, 4], default=4)
    parser.add_argument("--contrast", type=float, default=1.4)
    parser.add_argument(
        "--font",
        default="DejaVuSansMono.ttf"
    )

    args = parser.parse_args()

    generate_art(
        args.input,
        args.output,
        columns=args.columns,
        font_size=args.font_size,
        layers=args.layers,
        contrast=args.contrast,
        font_path=args.font
    )
