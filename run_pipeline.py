#!/usr/bin/env python3
"""
Main script to run the Basketball Highlight Detection Pipeline
Run this from the project root directory
"""

import sys
import os
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Import pipeline modules
from config import create_directories
from video_processor import extract_frames_from_video
from player_detector import detect_players_in_frames
from pose_estimator import estimate_poses_from_detections
from action_classifier import classify_actions_from_poses
from highlight_cutter import create_highlight_clips

def main():
    """Main function to run the pipeline"""
    print("🏀 Basketball Highlight Detection Pipeline")
    print("=" * 50)
    
    # Check if input video exists
    input_video = "input_videos/G7OKCvsDEN.mp4"
    if not os.path.exists(input_video):
        print(f"❌ Input video not found: {input_video}")
        print("Please place your video file in the input_videos/ directory")
        return
    
    print(f"📹 Processing video: {input_video}")
    
    # Create directories
    create_directories()
    
    # Run pipeline steps
    try:
        # Step 1: Extract frames
        print("\n1️⃣ Extracting frames...")
        frame_metadata = extract_frames_from_video(input_video)
        
        # Step 2: Detect players
        print("\n2️⃣ Detecting players...")
        frames_dir = "output/frames/G7OKCvsDEN"
        detection_summary = detect_players_in_frames(frames_dir)
        
        # Step 3: Estimate poses
        print("\n3️⃣ Estimating poses...")
        detections_dir = "output/detections/G7OKCvsDEN"
        pose_summary = estimate_poses_from_detections(detections_dir, frames_dir)
        
        # Step 4: Classify actions
        print("\n4️⃣ Classifying actions...")
        pose_dir = "output/pose/G7OKCvsDEN"
        frame_metadata_path = f"{frames_dir}/frame_metadata.json"
        classification_summary = classify_actions_from_poses(pose_dir, frame_metadata_path)
        
        # Step 5: Create highlight clips
        print("\n5️⃣ Creating highlight clips...")
        segments_path = "output/action_classifications/action_segments.json"
        highlight_summary = create_highlight_clips(input_video, segments_path, frame_metadata_path)
        
        # Print results
        print("\n" + "=" * 50)
        print("🎉 PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print(f"📊 Results:")
        print(f"  • Frames processed: {frame_metadata.get('total_frames', 0)}")
        print(f"  • Players detected: {detection_summary.get('total_players_detected', 0)}")
        print(f"  • Poses estimated: {pose_summary.get('total_players_processed', 0)}")
        print(f"  • Actions detected: {classification_summary.get('total_actions_detected', 0)}")
        print(f"  • Highlight clips: {highlight_summary.get('clips_created', 0)}")
        
        print(f"\n🎥 Check your highlight clips in: output/highlight_clips/")
        
    except Exception as e:
        print(f"\n❌ Pipeline failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main() 