"""
Demo script for the Basketball Highlight Detection Pipeline
Shows the pipeline structure and runs a basic test
"""

import os
import json
from pathlib import Path
from datetime import datetime

def create_demo_structure():
    """Create a demo output structure to show how the pipeline works"""
    print("Creating demo pipeline structure...")
    
    # Create demo directories
    demo_dirs = [
        "output/frames/G7OKCvsDEN",
        "output/detections/G7OKCvsDEN", 
        "output/pose/G7OKCvsDEN",
        "output/action_classifications",
        "output/highlight_clips/G7OKCvsDEN",
        "output/metadata"
    ]
    
    for directory in demo_dirs:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ Created: {directory}")
    
    # Create demo frame metadata
    frame_metadata = {
        "video_path": "G7OKCvsDEN.mp4",
        "fps": 30.0,
        "total_frames": 300,
        "sample_rate": 1,
        "extracted_frames": [
            {
                "frame_number": 0,
                "extracted_number": 0,
                "filename": "frame_000000.jpg",
                "timestamp": 0.0,
                "path": "output/frames/G7OKCvsDEN/frame_000000.jpg"
            },
            {
                "frame_number": 1,
                "extracted_number": 1,
                "filename": "frame_000001.jpg", 
                "timestamp": 0.033,
                "path": "output/frames/G7OKCvsDEN/frame_000001.jpg"
            }
        ],
        "frame_timestamps": {
            "frame_000000": 0.0,
            "frame_000001": 0.033
        }
    }
    
    metadata_path = "output/frames/G7OKCvsDEN/frame_metadata.json"
    with open(metadata_path, 'w') as f:
        json.dump(frame_metadata, f, indent=2)
    print(f"✓ Created: {metadata_path}")
    
    # Create demo detection results
    detection_data = {
        "frame_path": "output/frames/G7OKCvsDEN/frame_000000.jpg",
        "detection_image_path": "output/detections/G7OKCvsDEN/detection_frame_000000.jpg",
        "detections": [
            {
                "bbox": [100, 200, 150, 300],
                "confidence": 0.85,
                "class_id": 0,
                "class_name": "person"
            }
        ],
        "total_players": 1
    }
    
    detection_path = "output/detections/G7OKCvsDEN/detection_frame_000000.json"
    with open(detection_path, 'w') as f:
        json.dump(detection_data, f, indent=2)
    print(f"✓ Created: {detection_path}")
    
    # Create demo pose results
    pose_data = {
        "frame_path": "output/frames/G7OKCvsDEN/frame_000000.jpg",
        "players": [
            {
                "player_id": 0,
                "bbox": [100, 200, 150, 300],
                "keypoints": [
                    {
                        "name": "nose",
                        "x": 125.0,
                        "y": 220.0,
                        "confidence": 0.9
                    },
                    {
                        "name": "left_wrist",
                        "x": 110.0,
                        "y": 180.0,
                        "confidence": 0.8
                    },
                    {
                        "name": "right_wrist",
                        "x": 140.0,
                        "y": 175.0,
                        "confidence": 0.85
                    }
                ],
                "total_keypoints": 3
            }
        ],
        "total_players": 1
    }
    
    pose_path = "output/pose/G7OKCvsDEN/pose_frame_000000.json"
    with open(pose_path, 'w') as f:
        json.dump(pose_data, f, indent=2)
    print(f"✓ Created: {pose_path}")
    
    # Create demo action segments
    action_segments = [
        {
            "action": "dunk",
            "start_frame": "frame_000000",
            "start_time": 0.0,
            "end_frame": "frame_000001", 
            "end_time": 0.033,
            "duration": 0.033,
            "frames": ["frame_000000", "frame_000001"],
            "confidences": [0.85, 0.82],
            "avg_confidence": 0.835,
            "player_ids": [0, 0]
        }
    ]
    
    segments_path = "output/action_classifications/action_segments.json"
    with open(segments_path, 'w') as f:
        json.dump(action_segments, f, indent=2)
    print(f"✓ Created: {segments_path}")
    
    # Create demo pipeline state
    pipeline_state = {
        "video_path": "G7OKCvsDEN.mp4",
        "video_name": "G7OKCvsDEN",
        "start_time": datetime.now().isoformat(),
        "end_time": datetime.now().isoformat(),
        "steps_completed": [
            {
                "step": "Directory Setup",
                "duration": 0.1,
                "status": "success"
            },
            {
                "step": "Frame Extraction", 
                "duration": 2.5,
                "status": "success"
            },
            {
                "step": "Player Detection",
                "duration": 15.2,
                "status": "success"
            },
            {
                "step": "Pose Estimation",
                "duration": 8.7,
                "status": "success"
            },
            {
                "step": "Action Classification",
                "duration": 1.3,
                "status": "success"
            },
            {
                "step": "Highlight Cutting",
                "duration": 5.1,
                "status": "success"
            }
        ],
        "errors": [],
        "results": {
            "highlight_summary": {
                "clips_created": 1,
                "clips_by_type": {
                    "dunk": 1
                }
            }
        }
    }
    
    state_path = "output/pipeline_state_G7OKCvsDEN.json"
    with open(state_path, 'w') as f:
        json.dump(pipeline_state, f, indent=2)
    print(f"✓ Created: {state_path}")

def show_pipeline_info():
    """Show information about the pipeline structure"""
    print("\n" + "="*60)
    print("BASKETBALL HIGHLIGHT DETECTION PIPELINE")
    print("="*60)
    
    print("\n🏗️  Pipeline Architecture:")
    print("1. Video Processor (OpenCV)")
    print("   - Extracts frames from MP4 videos")
    print("   - Maintains frame timestamps and metadata")
    
    print("\n2. Player Detector (YOLOv8)")
    print("   - Detects basketball players in each frame")
    print("   - Outputs bounding boxes and confidence scores")
    
    print("\n3. Pose Estimator (MoveNet)")
    print("   - Estimates human pose keypoints")
    print("   - Tracks 17 body keypoints per player")
    
    print("\n4. Action Classifier (Rule-based)")
    print("   - Classifies dunks and three-point shots")
    print("   - Uses wrist height relative to body parts")
    
    print("\n5. Highlight Cutter (MoviePy)")
    print("   - Creates highlight clips from action segments")
    print("   - Maintains original video quality")
    
    print("\n📁 Output Structure:")
    print("output/")
    print("├── frames/           # Extracted video frames")
    print("├── detections/       # Player detection results")
    print("├── pose/            # Pose estimation results")
    print("├── action_classifications/  # Action segments")
    print("├── highlight_clips/ # Final highlight videos")
    print("└── metadata/        # Pipeline metadata")
    
    print("\n🎯 Action Detection Logic:")
    print("• Dunk: Wrists above nose level")
    print("• Three-point shot: Wrists above hip level")
    print("• Configurable thresholds for sensitivity")
    
    print("\n🚀 Usage:")
    print("python pipeline.py                    # Run complete pipeline")
    print("python video_processor.py            # Extract frames only")
    print("python player_detector.py            # Detect players only")
    print("python pose_estimator.py             # Estimate poses only")
    print("python action_classifier.py          # Classify actions only")
    print("python highlight_cutter.py           # Create clips only")

def check_dependencies():
    """Check if required dependencies are available"""
    print("\n🔍 Checking Dependencies:")
    
    dependencies = [
        ("opencv-python", "cv2"),
        ("ultralytics", "ultralytics"),
        ("tensorflow", "tensorflow"),
        ("tensorflow-hub", "tensorflow_hub"),
        ("moviepy", "moviepy"),
        ("numpy", "numpy"),
        ("Pillow", "PIL"),
        ("tqdm", "tqdm")
    ]
    
    missing = []
    for package, import_name in dependencies:
        try:
            __import__(import_name)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (missing)")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing dependencies: {', '.join(missing)}")
        print("Install with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies available!")
        return True

def main():
    """Run the demo"""
    print("🏀 Basketball Highlight Detection Pipeline - Demo")
    print("="*60)
    
    # Show pipeline information
    show_pipeline_info()
    
    # Check dependencies
    deps_available = check_dependencies()
    
    # Create demo structure
    print("\n📁 Creating demo structure...")
    create_demo_structure()
    
    print("\n" + "="*60)
    print("DEMO COMPLETED!")
    print("="*60)
    
    if deps_available:
        print("\n✅ Ready to run full pipeline!")
        print("Run: python pipeline.py")
    else:
        print("\n⚠️  Install dependencies first:")
        print("pip install -r requirements.txt")
        print("Then run: python pipeline.py")
    
    print("\n📖 For more information, see README.md")

if __name__ == "__main__":
    main() 