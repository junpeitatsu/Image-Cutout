import os
import argparse
from PIL import Image


def cut_out_images(
    image_path: str,
    cut_w: int,
    cut_h: int,
    output_dir: str|None = None,
    output_prefix: str|None = None,
    start_x: int = 0,
    start_y: int = 0,
    step_y: int = 1,
    step_x: int = 1,
    start_count: int = 0,
    lazy_cutout: bool = True,
) -> None:
    """Cut out images by a given width and height.

    Args:
        image_path: Path to the image file.
        output_path: Path to the output directory.
        output_prefix: Prefix for the output image files.
        cut_w: Width of the cut-out.
        cut_h: Height of the cut-out.
        start_x: Starting x coordinate. Defaults to 0.
        start_y: Starting y coordinate. Defaults to 0.
        step_y: Step size in y direction. Defaults to 1.
        step_x: Step size in x direction. Defaults to 1.
        start_count: Starting count. Defaults to 0.
    Returns:
        None
    """
    output_prefix = output_prefix or os.path.basename(image_path).split(".")[0]
    output_dir = output_dir or os.path.join(os.path.expanduser("~"), "Downloads")
    os.makedirs(output_dir, exist_ok=True)
    output_prefix = os.path.join(output_dir, output_prefix)

    img = Image.open(image_path)
    img_w, img_h = img.size
    count = start_count
    x = start_x
    y = start_y

    x_limit = img_w if lazy_cutout else img_w - cut_w + 1
    y_limit = img_h if lazy_cutout else img_h - cut_h + 1

    while x < x_limit:
        while y < y_limit:

            crop_box = (x, y, min(x + cut_w, img_w), min(y + cut_h, img_h))

            # Crop and save
            cropped = img.crop(crop_box)
            cropped.save(f"{output_prefix}-{count}.png")
            print(f"Saved {output_prefix}-{count}.png at ({x}, {y})")
            count += 1

            # Move down
            y += step_y + cut_h

        # Finished going down, move right
        x += step_x + cut_w


def main():
    parser = argparse.ArgumentParser(description="Cut out images from a Pokemon Pinball game image.")
    parser.add_argument("--image_path", type=str, help="Path to the Pokemon Pinball game image.")
    parser.add_argument("--output_dir", type=str, help="Directory to save output files. Defaults to current directory.")
    parser.add_argument("--output_prefix", type=str, help="Prefix for the output files.")
    parser.add_argument("--cut_width", type=int, help="Width of the cut-out.")
    parser.add_argument("--cut_height", type=int, help="Height of the cut-out.")
    parser.add_argument("--start_x", type=int, help="Starting x coordinate.", default=0)
    parser.add_argument("--start_y", type=int, help="Starting y coordinate.", default=0)
    parser.add_argument("--step_y", type=int, help="Step size in y direction.", default=1)
    parser.add_argument("--step_x", type=int, help="Step size in x direction.", default=1)
    parser.add_argument("--start_count", type=int, help="Starting count.", default=0)
    parser.add_argument("--strict_cutout", action="store_true", help="Skip partial tiles at edges instead of clamping.")
    args = parser.parse_args()

    cut_out_images(
        image_path=args.image_path,
        cut_w=args.cut_width,
        cut_h=args.cut_height,
        output_dir=args.output_dir,
        output_prefix=args.output_prefix,
        start_x=args.start_x,
        start_y=args.start_y,
        step_y=args.step_y,
        step_x=args.step_x,
        start_count=args.start_count,
        lazy_cutout=not args.strict_cutout,
    )

if __name__ == "__main__":
    main()