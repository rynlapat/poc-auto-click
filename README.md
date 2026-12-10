# poc-auto-click

A small proof of concept for desktop automation on macOS: the script finds the Calculator icon on screen by image matching, then clicks it to open the app.

## How it works

1. Takes a screenshot of the whole screen and searches it for `calculator_icon.png` using [PyAutoGUI](https://pyautogui.readthedocs.io/)'s `locateOnScreen` (grayscale, confidence 0.60).
2. Finds the center of the match. On a Retina display the screenshot is twice the size of the screen coordinate space, so the script divides the position by a scale factor of 2.
3. Clicks that point once.

If the icon is not found, the script prints a warning and does nothing.

## Requirements

- macOS with the Calculator icon visible on screen (for example, in the Dock)
- Python 3
- The terminal app you run the script from needs two permissions in **System Settings → Privacy & Security**:
  - **Screen Recording**, to take the screenshot
  - **Accessibility**, to control the mouse

```bash
pip install pyautogui opencv-python pillow
```

`opencv-python` is needed because the script uses the `confidence` option.

## Usage

Run it from this folder, so the script can find `calculator_icon.png`:

```bash
python3 poc_auto_click.py
```

## Notes

- The scale factor is fixed at 2. On a non-Retina display, change `SCALE_FACTOR` to 1.
- To click something else, replace `calculator_icon.png` with a screenshot of the target and adjust `confidence` if needed.
