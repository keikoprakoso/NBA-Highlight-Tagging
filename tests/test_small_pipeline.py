"""
Test script to run pipeline on a small subset of frames
"""

import os
import json
from pathlib import Path
from config import create_directories
from video_processor import VideoProcessor
from player_detector import PlayerDetector
from pose_estimator import PoseEstimator
from action_classifier import ActionClassifier
from highlight_cutter import HighlightCutter

def test_small_pipeline():
    """Test pipeline on first 10 frames only"""
    print("Testing pipeline on first 10 frames...")
    
    # Step 1: Create directories
    create_directories()
    
    # Step 2: Extract only first 10 frames
    video_path = "G7OKCvsDEN.mp4"
    frames_dir = "output/test_frames"
    
    processor = VideoProcessor(video_path, frames_dir)
    frame_metadata = processor.extract_frames(sample_rate=100)  # Extract every 100th frame
    
    # Limit to first 10 frames
    frame_metadata["extracted_frames"] = frame_metadata["extracted_frames"][:10]
    print(f"Extracted {len(frame_metadata['extracted_frames'])} test frames")
    
    # Step 3: Player detection
    detector = PlayerDetector()
    detection_summary = detector.process_frame_directory(frames_dir, "output/test_detections")
    
    # Step 4: Pose estimation
    estimator = PoseEstimator()
    pose_summary = estimator.process_detection_directory(
        "output/test_detections", 
        frames_dir, 
        "output/test_pose"
    )
    
    # Step 5: Action classification
    classifier = ActionClassifier()
    classification_summary = classifier.process_pose_directory(
        "output/test_pose",
        f"{frames_dir}/frame_metadata.json",
        "output/test_classifications"
    )
    
    # Step 6: Highlight cutting (if any actions found)
    if classification_summary["action_segments"] > 0:
        cutter = HighlightCutter()
        highlight_summary = cutter.process_action_segments(
            video_path,
            "output/test_classifications/action_segments.json",
            f"{frames_dir}/frame_metadata.json",
            "output/test_highlights"
        )
    else:
        print("No action segments found for highlight cutting")
        highlight_summary = {"clips_created": 0}
    
    # Print results
    print("\n" + "="*50)
    print("SMALL PIPELINE TEST RESULTS")
    print("="*50)
    print(f"Frames processed: {len(frame_metadata['extracted_frames'])}")
    print(f"Players detected: {detection_summary['total_players_detected']}")
    print(f"Players with pose: {pose_summary['total_players_processed']}")
    print(f"Actions detected: {classification_summary['total_actions_detected']}")
    print(f"Action segments: {classification_summary['action_segments']}")
    print(f"Highlight clips: {highlight_summary['clips_created']}")
    
    return {
        "frame_metadata": frame_metadata,
        "detection_summary": detection_summary,
        "pose_summary": pose_summary,
        "classification_summary": classification_summary,
        "highlight_summary": highlight_summary
    }

if __name__ == "__main__":
    results = test_small_pipeline()
    print("\nTest completed successfully!") 