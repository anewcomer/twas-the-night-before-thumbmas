# Twas the Night Before Thumbmas

A MicroPython application for the [Thumby](https://thumby.us/) gaming platform that displays the classic Christmas poem "'Twas the Night Before Christmas" by Clement Clarke Moore.

## Description

This app displays the full text of the beloved Christmas poem as a continuous scrolling display on the Thumby's 72x40 pixel OLED screen. The poem loops indefinitely, creating a festive display perfect for the holiday season.

## Features

- **Full Poem Text**: Complete, authentic text of "'Twas the Night Before Christmas" (1823)
- **Automatic Scrolling**: Text scrolls smoothly and continuously
- **Pause/Resume**: Press A or B button to pause/resume the scrolling
- **Speed Control**: 
  - Press D-pad Up or Right to slow down scrolling
  - Press D-pad Down or Left to speed up scrolling
- **Visual Indicator**: Small pause icon appears in the corner when paused
- **Infinite Loop**: Poem automatically restarts when it reaches the end

## Installation

1. Copy `TTNBC.py` to your Thumby device
2. Launch the app from the Thumby menu

## Controls

| Button | Action |
|--------|--------|
| A Button | Toggle pause/resume |
| B Button | Toggle pause/resume |
| D-pad Up | Slow down scrolling |
| D-pad Right | Slow down scrolling |
| D-pad Down | Speed up scrolling |
| D-pad Left | Speed up scrolling |

## Technical Details

- Uses only the native Thumby SDK (no custom fonts or graphics)
- Text wrapping automatically adjusts to fit the small screen
- Efficient rendering - only draws visible text lines
- Frame rate: 30 FPS
- Speed range: 0.25 to 8.0 pixels per frame

## About the Poem

"'Twas the Night Before Christmas" (originally titled "A Visit from St. Nicholas") was written by Clement Clarke Moore in 1823. It has become one of the most beloved Christmas poems and is largely responsible for our modern conception of Santa Claus.

## License

See [LICENSE](LICENSE) file for details.