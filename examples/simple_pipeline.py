"""
Simplified Basketball Highlight Detection Pipeline
Demonstrates the pipeline without complex pose estimation
"""

import os
import json
from pathlib import Path
from config import create_directories
from video_processor import VideoProcessor
from player_detector import PlayerDetector
from action_classifier import ActionClassifier
from highlight_cutter import HighlightCutter

def create_mock_pose_data(detection_data, frame_height=720):
    """Create mock pose data for demonstration"""
    pose_data = {
        "frame_path": detection_data.get("frame_path", "unknown"),
        "players": []
    }
    
    for i, detection in enumerate(detection_data["detections"]):
        bbox = detection["bbox"]
        x1, y1, x2, y2 = bbox
        
        # Create mock keypoints based on bounding box
        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2
        height = y2 - y1
        width = x2 - x1
        
        # Mock keypoints for demonstration
        keypoints = [
            {
                "name": "nose",
                "x": center_x,
                "y": center_y - height * 0.1,
                "confidence": 0.9
            },
            {
                "name": "left_wrist",
                "x": center_x - width * 0.3,
                "y": center_y - height * 0.3,
                "confidence": 0.8
            },
            {
                "name": "right_wrist",
                "x": center_x + width * 0.3,
                "y": center_y - height * 0.3,
                "confidence": 0.8
            },
            {
                "name": "left_hip",
                "x": center_x - width * 0.2,
                "y": center_y + height * 0.2,
                "confidence": 0.9
            },
            {
                "name": "right_hip",
                "x": center_x + width * 0.2,
                "y": center_y + height * 0.2,
                "confidence": 0.9
            }
        ]
        
        player_pose = {
            "player_id": i,
            "bbox": bbox,
            "keypoints": keypoints,
            "total_keypoints": len(keypoints)
        }
        
        pose_data["players"].append(player_pose)
    
    pose_data["total_players"] = len(pose_data["players"])
    return pose_data

def run_simple_pipeline():
    """Run simplified pipeline without complex pose estimation"""
    print("Running Simplified Basketball Highlight Detection Pipeline")
    print("="*60)
    
    # Step 1: Create directories
    create_directories()
    
    # Step 2: Extract frames (small sample)
    video_path = "G7OKCvsDEN.mp4"
    frames_dir = "output/simple_frames"
    
    processor = VideoProcessor(video_path, frames_dir)
    frame_metadata = processor.extract_frames(sample_rate=50)  # Extract every 50th frame
    
    # Limit to first 20 frames for demo
    frame_metadata["extracted_frames"] = frame_metadata["extracted_frames"][:20]
    print(f"Extracted {len(frame_metadata['extracted_frames'])} frames")
    
    # Step 3: Player detection
    detector = PlayerDetector()
    detection_summary = detector.process_frame_directory(frames_dir, "output/simple_detections")
    
    # Step 4: Create mock pose data
    print("Creating mock pose data for demonstration...")
    pose_dir = Path("output/simple_pose")
    pose_dir.mkdir(parents=True, exist_ok=True)
    
    total_players_processed = 0
    
    for detection_file in sorted(Path("output/simple_detections").glob("detection_*.json")):
        if "summary" in detection_file.name:
            continue
        with open(detection_file, 'r') as f:
            detection_data = json.load(f)
        
        # Create mock pose data
        pose_data = create_mock_pose_data(detection_data)
        total_players_processed += pose_data["total_players"]
        
        # Save mock pose data
        pose_filename = f"pose_{detection_file.stem.replace('detection_', '')}.json"
        pose_path = pose_dir / pose_filename
        with open(pose_path, 'w') as f:
            json.dump(pose_data, f, indent=2)
    
    print(f"Created mock pose data for {total_players_processed} players")
    
    # Step 5: Action classification
    classifier = ActionClassifier()
    classification_summary = classifier.process_pose_directory(
        "output/simple_pose",
        f"{frames_dir}/frame_metadata.json",
        "output/simple_classifications"
    )
    
    # Step 6: Highlight cutting (if any actions found)
    if classification_summary["action_segments"] > 0:
        cutter = HighlightCutter()
        highlight_summary = cutter.process_action_segments(
            video_path,
            "output/simple_classifications/action_segments.json",
            f"{frames_dir}/frame_metadata.json",
            "output/simple_highlights"
        )
    else:
        print("No action segments found for highlight cutting")
        highlight_summary = {"clips_created": 0}
    
    # Print results
    print("\n" + "="*60)
    print("SIMPLIFIED PIPELINE RESULTS")
    print("="*60)
    print(f"Frames processed: {len(frame_metadata['extracted_frames'])}")
    print(f"Players detected: {detection_summary['total_players_detected']}")
    print(f"Players with pose: {total_players_processed}")
    print(f"Actions detected: {classification_summary['total_actions_detected']}")
    print(f"Action segments: {classification_summary['action_segments']}")
    print(f"Highlight clips: {highlight_summary['clips_created']}")
    
    # Show action breakdown
    if classification_summary["segments_by_type"]:
        print("\nAction breakdown:")
        for action_type, count in classification_summary["segments_by_type"].items():
            print(f"  {action_type}: {count}")
    
    return {
        "frame_metadata": frame_metadata,
        "detection_summary": detection_summary,
        "pose_summary": {"total_players_processed": total_players_processed},
        "classification_summary": classification_summary,
        "highlight_summary": highlight_summary
    }

if __name__ == "__main__":
    results = run_simple_pipeline()
    print("\nSimplified pipeline completed successfully!") 