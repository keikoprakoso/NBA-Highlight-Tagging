"""
Action Classification Module
Uses rule-based logic to classify basketball actions from pose keypoints
"""

import json
import numpy as np
from pathlib import Path
from tqdm import tqdm
import sys
sys.path.append('..')
from config import (
    DUNK_WRIST_HEIGHT_THRESHOLD, 
    THREE_POINT_WRIST_HEIGHT_THRESHOLD,
    MIN_ACTION_FRAMES,
    MAX_ACTION_FRAMES
)

class ActionClassifier:
    def __init__(self, 
                 dunk_threshold=DUNK_WRIST_HEIGHT_THRESHOLD,
                 three_point_threshold=THREE_POINT_WRIST_HEIGHT_THRESHOLD,
                 min_action_frames=MIN_ACTION_FRAMES,
                 max_action_frames=MAX_ACTION_FRAMES):
        """
        Initialize action classifier
        
        Args:
            dunk_threshold (float): Height threshold for dunk detection
            three_point_threshold (float): Height threshold for 3pt shot detection
            min_action_frames (int): Minimum consecutive frames for action
            max_action_frames (int): Maximum frames to include in action
        """
        self.dunk_threshold = dunk_threshold
        self.three_point_threshold = three_point_threshold
        self.min_action_frames = min_action_frames
        self.max_action_frames = max_action_frames
        
        print(f"Action classifier initialized:")
        print(f"  Dunk threshold: {dunk_threshold}")
        print(f"  Three-point threshold: {three_point_threshold}")
        print(f"  Min action frames: {min_action_frames}")
        print(f"  Max action frames: {max_action_frames}")
    
    def get_keypoint_by_name(self, keypoints, name):
        """Get keypoint by name"""
        for kp in keypoints:
            if kp["name"] == name:
                return kp
        return None
    
    def calculate_relative_height(self, keypoints, frame_height):
        """
        Calculate relative heights of keypoints
        
        Args:
            keypoints (list): List of keypoint dictionaries
            frame_height (int): Frame height in pixels
            
        Returns:
            dict: Relative heights of keypoints
        """
        heights = {}
        
        # Get key body parts
        nose = self.get_keypoint_by_name(keypoints, "nose")
        left_wrist = self.get_keypoint_by_name(keypoints, "left_wrist")
        right_wrist = self.get_keypoint_by_name(keypoints, "right_wrist")
        left_hip = self.get_keypoint_by_name(keypoints, "left_hip")
        right_hip = self.get_keypoint_by_name(keypoints, "right_hip")
        left_ankle = self.get_keypoint_by_name(keypoints, "left_ankle")
        right_ankle = self.get_keypoint_by_name(keypoints, "right_ankle")
        
        if nose:
            # Calculate relative heights (0 = bottom of frame, 1 = top of frame)
            nose_height = 1.0 - (nose["y"] / frame_height)
            heights["nose"] = nose_height
            
            if left_wrist:
                left_wrist_height = 1.0 - (left_wrist["y"] / frame_height)
                heights["left_wrist"] = left_wrist_height
            
            if right_wrist:
                right_wrist_height = 1.0 - (right_wrist["y"] / frame_height)
                heights["right_wrist"] = right_wrist_height
            
            if left_hip:
                left_hip_height = 1.0 - (left_hip["y"] / frame_height)
                heights["left_hip"] = left_hip_height
            
            if right_hip:
                right_hip_height = 1.0 - (right_hip["y"] / frame_height)
                heights["right_hip"] = right_hip_height
            
            if left_ankle:
                left_ankle_height = 1.0 - (left_ankle["y"] / frame_height)
                heights["left_ankle"] = left_ankle_height
            
            if right_ankle:
                right_ankle_height = 1.0 - (right_ankle["y"] / frame_height)
                heights["right_ankle"] = right_ankle_height
        
        return heights
    
    def classify_dunk(self, keypoints, frame_height):
        """
        Classify if pose indicates a dunk
        
        Args:
            keypoints (list): List of keypoint dictionaries
            frame_height (int): Frame height in pixels
            
        Returns:
            dict: Dunk classification result
        """
        heights = self.calculate_relative_height(keypoints, frame_height)
        
        if not heights or "nose" not in heights:
            return {"is_dunk": False, "confidence": 0.0, "reason": "No nose keypoint detected"}
        
        # Check if wrists are above nose level (dunk indicator)
        left_wrist_above = heights.get("left_wrist", 0) > heights["nose"] + self.dunk_threshold
        right_wrist_above = heights.get("right_wrist", 0) > heights["nose"] + self.dunk_threshold
        
        # At least one wrist should be significantly above nose
        is_dunk = left_wrist_above or right_wrist_above
        
        # Calculate confidence based on how high wrists are
        max_wrist_height = max(heights.get("left_wrist", 0), heights.get("right_wrist", 0))
        confidence = min(1.0, (max_wrist_height - heights["nose"]) / self.dunk_threshold)
        
        reason = "Dunk detected" if is_dunk else "Wrists not high enough for dunk"
        
        return {
            "is_dunk": is_dunk,
            "confidence": confidence,
            "reason": reason,
            "heights": heights
        }
    
    def classify_three_point_shot(self, keypoints, frame_height):
        """
        Classify if pose indicates a three-point shot
        
        Args:
            keypoints (list): List of keypoint dictionaries
            frame_height (int): Frame height in pixels
            
        Returns:
            dict: Three-point shot classification result
        """
        heights = self.calculate_relative_height(keypoints, frame_height)
        
        if not heights or "nose" not in heights:
            return {"is_three_point": False, "confidence": 0.0, "reason": "No nose keypoint detected"}
        
        # Check if at least one wrist is above hip level (shooting indicator)
        left_wrist_above_hip = heights.get("left_wrist", 0) > heights.get("left_hip", 0) + self.three_point_threshold
        right_wrist_above_hip = heights.get("right_wrist", 0) > heights.get("right_hip", 0) + self.three_point_threshold
        
        # At least one wrist should be above hip level
        is_three_point = left_wrist_above_hip or right_wrist_above_hip
        
        # Calculate confidence based on wrist height relative to hip
        max_wrist_height = max(heights.get("left_wrist", 0), heights.get("right_wrist", 0))
        max_hip_height = max(heights.get("left_hip", 0), heights.get("right_hip", 0))
        confidence = min(1.0, (max_wrist_height - max_hip_height) / self.three_point_threshold)
        
        reason = "Three-point shot detected" if is_three_point else "Wrists not high enough for shot"
        
        return {
            "is_three_point": is_three_point,
            "confidence": confidence,
            "reason": reason,
            "heights": heights
        }
    
    def classify_frame(self, pose_data, frame_height):
        """
        Classify actions in a single frame
        
        Args:
            pose_data (dict): Pose estimation results for a frame
            frame_height (int): Frame height in pixels
            
        Returns:
            dict: Action classification results
        """
        frame_results = {
            "frame_path": pose_data["frame_path"],
            "actions": []
        }
        
        for player in pose_data["players"]:
            keypoints = player["keypoints"]
            
            # Classify actions for this player
            dunk_result = self.classify_dunk(keypoints, frame_height)
            three_point_result = self.classify_three_point_shot(keypoints, frame_height)
            
            # Determine primary action
            primary_action = "none"
            confidence = 0.0
            
            if dunk_result["is_dunk"] and dunk_result["confidence"] > three_point_result["confidence"]:
                primary_action = "dunk"
                confidence = dunk_result["confidence"]
            elif three_point_result["is_three_point"]:
                primary_action = "three_point"
                confidence = three_point_result["confidence"]
            
            player_action = {
                "player_id": player["player_id"],
                "primary_action": primary_action,
                "confidence": confidence,
                "dunk_classification": dunk_result,
                "three_point_classification": three_point_result,
                "keypoint_count": player["total_keypoints"]
            }
            
            frame_results["actions"].append(player_action)
        
        return frame_results
    
    def group_consecutive_actions(self, frame_classifications, frame_timestamps):
        """
        Group consecutive frames with the same action into segments
        
        Args:
            frame_classifications (dict): Action classifications for all frames
            frame_timestamps (dict): Timestamp mapping for frames
            
        Returns:
            list: List of action segments
        """
        segments = []
        current_segment = None
        
        # Sort frames by timestamp
        sorted_frames = sorted(frame_classifications.keys(), 
                             key=lambda x: frame_timestamps.get(x, 0))
        
        for frame_name in sorted_frames:
            frame_data = frame_classifications[frame_name]
            timestamp = frame_timestamps.get(frame_name, 0)
            
            # Find the best action in this frame
            best_action = "none"
            best_confidence = 0.0
            best_player_id = None
            
            for action in frame_data["actions"]:
                if action["confidence"] > best_confidence:
                    best_action = action["primary_action"]
                    best_confidence = action["confidence"]
                    best_player_id = action["player_id"]
            
            # Start new segment or continue current one
            if current_segment is None:
                if best_action != "none":
                    current_segment = {
                        "action": best_action,
                        "start_frame": frame_name,
                        "start_time": timestamp,
                        "frames": [frame_name],
                        "confidences": [best_confidence],
                        "player_ids": [best_player_id]
                    }
            else:
                # Check if we should continue current segment
                if (best_action == current_segment["action"] and 
                    len(current_segment["frames"]) < self.max_action_frames):
                    current_segment["frames"].append(frame_name)
                    current_segment["confidences"].append(best_confidence)
                    current_segment["player_ids"].append(best_player_id)
                else:
                    # End current segment if it meets minimum length
                    if len(current_segment["frames"]) >= self.min_action_frames:
                        current_segment["end_frame"] = frame_name
                        current_segment["end_time"] = timestamp
                        current_segment["duration"] = timestamp - current_segment["start_time"]
                        current_segment["avg_confidence"] = np.mean(current_segment["confidences"])
                        segments.append(current_segment)
                    
                    # Start new segment if there's a new action
                    if best_action != "none":
                        current_segment = {
                            "action": best_action,
                            "start_frame": frame_name,
                            "start_time": timestamp,
                            "frames": [frame_name],
                            "confidences": [best_confidence],
                            "player_ids": [best_player_id]
                        }
                    else:
                        current_segment = None
        
        # Handle final segment
        if current_segment and len(current_segment["frames"]) >= self.min_action_frames:
            # Use last frame as end
            last_frame = current_segment["frames"][-1]
            current_segment["end_frame"] = last_frame
            current_segment["end_time"] = frame_timestamps.get(last_frame, 0)
            current_segment["duration"] = current_segment["end_time"] - current_segment["start_time"]
            current_segment["avg_confidence"] = np.mean(current_segment["confidences"])
            segments.append(current_segment)
        
        return segments
    
    def process_pose_directory(self, pose_dir, frame_metadata_path, output_dir=None):
        """
        Process all pose files in a directory
        
        Args:
            pose_dir (str): Directory containing pose estimation results
            frame_metadata_path (str): Path to frame metadata file
            output_dir (str): Output directory for classification results
            
        Returns:
            dict: Action classification summary
        """
        pose_dir = Path(pose_dir)
        
        if output_dir is None:
            output_dir = pose_dir.parent / "action_classifications"
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Load frame metadata
        with open(frame_metadata_path, 'r') as f:
            frame_metadata = json.load(f)
        
        frame_timestamps = frame_metadata["frame_timestamps"]
        frame_height = 720  # Default, will be updated from first frame
        
        # Get all pose files
        pose_files = sorted(pose_dir.glob("pose_*.json"))
        
        if not pose_files:
            raise ValueError(f"No pose files found in {pose_dir}")
        
        print(f"Processing {len(pose_files)} pose files for action classification...")
        
        frame_classifications = {}
        total_actions_detected = 0
        
        with tqdm(pose_files, desc="Classifying actions") as pbar:
            for pose_file in pbar:
                try:
                    # Load pose data
                    with open(pose_file, 'r') as f:
                        pose_data = json.load(f)
                    
                    # Get frame height from first frame
                    if frame_height == 720:  # Default value
                        import cv2
                        frame = cv2.imread(pose_data["frame_path"])
                        if frame is not None:
                            frame_height = frame.shape[0]
                    
                    # Classify actions
                    classification = self.classify_frame(pose_data, frame_height)
                    frame_classifications[pose_file.stem] = classification
                    
                    # Count actions
                    for action in classification["actions"]:
                        if action["primary_action"] != "none":
                            total_actions_detected += 1
                    
                    # Save individual frame classification
                    classification_path = output_dir / f"classification_{pose_file.stem}.json"
                    with open(classification_path, 'w') as f:
                        json.dump(classification, f, indent=2)
                    
                except Exception as e:
                    print(f"Error processing {pose_file}: {e}")
                    continue
        
        # Group consecutive actions
        segments = self.group_consecutive_actions(frame_classifications, frame_timestamps)
        
        # Save segments
        segments_path = output_dir / "action_segments.json"
        with open(segments_path, 'w') as f:
            json.dump(segments, f, indent=2)
        
        # Create summary
        summary = {
            "frames_processed": len(frame_classifications),
            "total_actions_detected": total_actions_detected,
            "action_segments": len(segments),
            "segments_by_type": {},
            "segments": segments
        }
        
        # Count segments by type
        for segment in segments:
            action_type = segment["action"]
            if action_type not in summary["segments_by_type"]:
                summary["segments_by_type"][action_type] = 0
            summary["segments_by_type"][action_type] += 1
        
        # Save summary
        summary_path = output_dir / "classification_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"Action classification completed!")
        print(f"  Frames processed: {len(frame_classifications)}")
        print(f"  Total actions detected: {total_actions_detected}")
        print(f"  Action segments: {len(segments)}")
        for action_type, count in summary["segments_by_type"].items():
            print(f"    {action_type}: {count}")
        print(f"  Results saved to: {output_dir}")
        
        return summary

def classify_actions_from_poses(pose_dir, frame_metadata_path, output_dir=None):
    """
    Convenience function to classify actions from pose directory
    
    Args:
        pose_dir (str): Directory containing pose estimation results
        frame_metadata_path (str): Path to frame metadata file
        output_dir (str): Output directory for classification results
        
    Returns:
        dict: Action classification summary
    """
    classifier = ActionClassifier()
    return classifier.process_pose_directory(pose_dir, frame_metadata_path, output_dir)

if __name__ == "__main__":
    # Test with pose results
    pose_dir = "output/pose/G7OKCvsDEN"
    frame_metadata_path = "output/frames/G7OKCvsDEN/frame_metadata.json"
    
    if Path(pose_dir).exists() and Path(frame_metadata_path).exists():
        summary = classify_actions_from_poses(pose_dir, frame_metadata_path)
        print("Action classification completed successfully!")
    else:
        print(f"Pose directory or frame metadata not found! Please run previous modules first.") 