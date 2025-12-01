# Hand Tracking with MediaPipe

A real-time hand tracking application using OpenCV and MediaPipe.

## Features

- Real-time hand detection and tracking
- Visual landmarks and connections overlay
- Mirror-effect video feed
- FPS counter display
- Support for multiple hands

## Requirements

- Python 3.11 or 3.12
- opencv-python
- mediapipe

## Installation

1. Clone the repository:
```bash
git clone https://github.com/PUNYAISSAR/handtrack.git
cd handtrack
```

2. Install dependencies:
```bash
pip install opencv-python mediapipe
```

Or if using Anaconda:
```bash
conda create -n hand-track python=3.11
conda activate hand-track
pip install opencv-python mediapipe
```

## Usage

Run the main script:
```bash
python main.py
```

- The webcam will open and display the video feed
- Show your hand(s) to the camera to see the tracking in action
- Press **'q'** to quit

## How It Works

1. Captures video from the default webcam
2. Converts each frame to RGB for MediaPipe processing
3. Detects hand landmarks using MediaPipe Hands solution
4. Draws landmarks and connections on the frame
5. Flips the frame horizontally for a mirror effect
6. Displays FPS in the top-left corner

## License

MIT License
