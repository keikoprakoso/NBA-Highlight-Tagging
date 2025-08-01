"""
Configuration file for the Basketball Highlight Detection Pipeline
"""

import os
from pathlib import Path

# Project structure
PROJECT_ROOT = Path(__file__).parent
INPUT_VIDEO_DIR = PROJECT_ROOT / "input_videos"
OUTPUT_DIR = PROJECT_ROOT / "output"
FRAMES_DIR = OUTPUT_DIR / "frames"
DETECTIONS_DIR = OUTPUT_DIR / "detections"
POSE_DIR = OUTPUT_DIR / "pose"
HIGHLIGHT_CLIPS_DIR = OUTPUT_DIR / "highlight_clips"
METADATA_DIR = OUTPUT_DIR / "metadata"

# Video processing parameters
FRAME_RATE = 30  # FPS for frame extraction
FRAME_SAMPLE_RATE = 30  # Extract every Nth frame (30 = 1 frame per second)

# YOLOv8 detection parameters
YOLO_MODEL = "yolov8n.pt"  # Model size: n=nano, s=small, m=medium, l=large, x=xlarge
CONFIDENCE_THRESHOLD = 0.5
CLASS_NAMES = ["person"]  # Focus on person detection for basketball players

# Pose estimation parameters
POSE_MODEL = "movenet"  # Options: "movenet", "openpose"
POSE_CONFIDENCE_THRESHOLD = 0.3

# Action classification parameters
DUNK_WRIST_HEIGHT_THRESHOLD = 0.7  # Wrists must be above this relative height for dunk
THREE_POINT_WRIST_HEIGHT_THRESHOLD = 0.6  # Wrists must be above this relative height for 3pt
MIN_ACTION_FRAMES = 3  # Minimum consecutive frames to consider an action
MAX_ACTION_FRAMES = 15  # Maximum frames to include in a highlight clip

# Highlight clip parameters
HIGHLIGHT_PADDING_FRAMES = 5  # Extra frames before/after detected action
MIN_CLIP_DURATION = 1.0  # Minimum clip duration in seconds
MAX_CLIP_DURATION = 5.0  # Maximum clip duration in seconds

# Create directories if they don't exist
def create_directories():
    """Create all necessary directories for the pipeline"""
    directories = [
        INPUT_VIDEO_DIR,
        OUTPUT_DIR,
        FRAMES_DIR,
        DETECTIONS_DIR,
        POSE_DIR,
        HIGHLIGHT_CLIPS_DIR,
        METADATA_DIR
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"Created directory: {directory}")

if __name__ == "__main__":
    create_directories() 