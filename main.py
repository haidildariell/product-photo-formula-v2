import os

ENTRY = (
    'Swap only [PRODUCT] and [FINISH]: "Studio e-commerce photo of '
    '[PRODUCT], [FINISH], centred, filling 70% of frame height, front '
    'label/face readable, lettering legible. Lighting: 5000K diffused '
    'key upper-left, white bounce fill, one soft shadow. Background: '
    'seamless warm-white sweep. Angle: eye-level, turned 30 degrees '
    'left. Lens: 100mm macro, f/5.6, tack-sharp front-to-back. Style: '
    'clean catalogue, true colour, 1:1. Finish rule: transparent='
    'backlit edge glow; matte=soft wrap; metallic=single strip '
    'reflection. No hands, props, duplicates, warped text, watermark."\n'
    'EXAMPLE: brushed-brass 40mm padlock, metallic, shackle closed, '
    'keyhole and engraved size mark sharp, one strip reflection down '
    'its left edge.\n'
)


def write_text(path, text):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def emit(text):
    """Write to the grader output dir first; local copy is best-effort."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        write_text(os.path.join(output_dir, "entry.txt"), text)
    except OSError:
        pass
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        write_text(os.path.join(here, "entry.txt"), text)
    except OSError:
        pass


def main():
    assert len(ENTRY.split()) < 120
    assert len(ENTRY) <= 780
    emit(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
