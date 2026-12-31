# Minecraft Circle Generator · RingMason

**Plan pixel circles and ellipses with row coordinates and exact block counts.**

[Download ZIP](https://github.com/vbqu/minecraft-circle-generator/archive/refs/heads/main.zip) · by [vbqu](https://github.com/vbqu) · [MIT](LICENSE)

![RingMason with the built-in example](preview.png)

## Start here

Extract the entire ZIP and open **index.html** in a recent Chromium browser. The example is editable. Reset restores the demo and discards current edits.

Each CSV line is one continuous run. Coordinates start at 1 in the top left. Both endpoints are included.

Set equal dimensions for a circle. The shape tests each cell center against an outer ellipse and subtracts a smaller concentric ellipse for the wall. A very thick wall fills the shape. The selected row is highlighted in the PNG. The CSV is independent of that highlight.

Use **Download** to save `rows.csv`. The example and your edits stay on your device.

## Optional Windows setup

Run **Install.cmd** after extracting. This copies the app into `%LOCALAPPDATA%\Programs\RingMason` and adds **RingMason.cmd** to the Start menu. Remove that folder and the launcher under `%APPDATA%\Microsoft\Windows\Start Menu\Programs` to uninstall. The installer has not been tested on Windows.

## Development

Edit **index.html** directly. No build step, network requests or accounts. Project code is [MIT](LICENSE).

Run the offline Chromium checks with Python 3.10+.

```sh
python -m pip install playwright pillow
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the README preview or `CHROMIUM` to select an installed executable.
