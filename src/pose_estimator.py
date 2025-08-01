"""
Pose Estimation Module using TensorFlow MoveNet
Estimates human pose keypoints from detected player regions
"""

import cv2
import numpy as np
import tensorflow as tf
import tensorflow_hub as hub
from pathlib import Path
import json
from tqdm import tqdm
import sys
sys.path.append('..')
from config import POSE_DIR, POSE_CONFIDENCE_THRESHOLD

class PoseEstimator:
    def __init__(self, model_name="movenet", confidence_threshold=POSE_CONFIDENCE_THRESHOLD):
        """
        Initialize pose estimator
        
        Args:
            model_name (str): Model to use ("movenet" or "openpose")
            confidence_threshold (float): Confidence threshold for keypoints
        """
        self.model_name = model_name
        self.confidence_threshold = confidence_threshold
        
        if model_name == "movenet":
            self.model = hub.load("https://tfhub.dev/google/movenet/singlepose/lightning/4")
            self.movenet = self.model.signatures['serving_default']
            print("Loaded MoveNet Lightning model")
        else:
            raise ValueError(f"Unsupported model: {model_name}")
        
        # MoveNet keypoint mapping
        self.keypoint_names = [
            "nose", "left_eye", "right_eye", "left_ear", "right_ear",
            "left_shoulder", "right_shoulder", "left_elbow", "right_elbow",
            "left_wrist", "right_wrist", "left_hip", "right_hip",
            "left_knee", "right_knee", "left_ankle", "right_ankle"
        ]
    
    def preprocess_image(self, image, bbox):
        """
        Preprocess image for MoveNet
        
        Args:
            image: Input image
            bbox: Bounding box [x1, y1, x2, y2]
            
        Returns:
            tuple: (processed_image, crop_info)
        """
        x1, y1, x2, y2 = bbox
        x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
        
        # Crop to bounding box
        cropped = image[y1:y2, x1:x2]
        
        if cropped.size == 0:
            return None, None
        
        # Resize to 256x256 (MoveNet input size)
        resized = cv2.resize(cropped, (256, 256))
        
        # Convert to RGB and scale to 0-255 range for MoveNet
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        # MoveNet expects uint8 input (0-255 range)
        input_image = np.expand_dims(rgb, axis=0)
        
        crop_info = {
            "original_bbox": bbox,
            "crop_coords": [x1, y1, x2, y2],
            "resize_factor": [256/(x2-x1), 256/(y2-y1)]
        }
        
        return input_image, crop_info
    
    def estimate_pose(self, frame_path, detection_data, output_dir=None):
        """
        Estimate pose for detected players in a frame
        
        Args:
            frame_path (str): Path to input frame
            detection_data (dict): Player detection results
            output_dir (str): Output directory for pose results
            
        Returns:
            dict: Pose estimation results
        """
        frame_path = Path(frame_path)
        
        # Create output directory
        if output_dir is None:
            output_dir = POSE_DIR / frame_path.parent.name
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Load frame
        frame = cv2.imread(str(frame_path))
        if frame is None:
            raise ValueError(f"Could not load frame: {frame_path}")
        
        pose_results = {
            "frame_path": str(frame_path),
            "players": []
        }
        
        pose_visualization = frame.copy()
        
        # Process each detected player
        for i, detection in enumerate(detection_data["detections"]):
            bbox = detection["bbox"]
            
            # Preprocess image
            input_image, crop_info = self.preprocess_image(frame, bbox)
            if input_image is None:
                continue
            
            # Run pose estimation
            if self.model_name == "movenet":
                # Convert numpy array to tensor with correct dtype
                input_tensor = tf.convert_to_tensor(input_image, dtype=tf.int32)
                results = self.movenet(input=input_tensor)
                keypoints = results['output_0'].numpy()
                
                # Process keypoints
                keypoints = keypoints[0, 0, :, :]  # Remove batch and person dimensions
                
                # Convert to list of keypoints with confidence
                processed_keypoints = []
                for j, (y, x, confidence) in enumerate(keypoints):
                    if confidence >= self.confidence_threshold:
                        # Convert back to original image coordinates
                        orig_x = (x * crop_info["resize_factor"][0]) + crop_info["crop_coords"][0]
                        orig_y = (y * crop_info["resize_factor"][1]) + crop_info["crop_coords"][1]
                        
                        keypoint = {
                            "name": self.keypoint_names[j],
                            "x": float(orig_x),
                            "y": float(orig_y),
                            "confidence": float(confidence)
                        }
                        processed_keypoints.append(keypoint)
                        
                        # Draw keypoint on visualization
                        cv2.circle(pose_visualization, 
                                 (int(orig_x), int(orig_y)), 3, (0, 0, 255), -1)
                
                # Draw connections between keypoints
                connections = [
                    ("left_shoulder", "right_shoulder"),
                    ("left_shoulder", "left_elbow"),
                    ("right_shoulder", "right_elbow"),
                    ("left_elbow", "left_wrist"),
                    ("right_elbow", "right_wrist"),
                    ("left_shoulder", "left_hip"),
                    ("right_shoulder", "right_hip"),
                    ("left_hip", "right_hip"),
                    ("left_hip", "left_knee"),
                    ("right_hip", "right_knee"),
                    ("left_knee", "left_ankle"),
                    ("right_knee", "right_ankle")
                ]
                
                for connection in connections:
                    start_kp = next((kp for kp in processed_keypoints if kp["name"] == connection[0]), None)
                    end_kp = next((kp for kp in processed_keypoints if kp["name"] == connection[1]), None)
                    
                    if start_kp and end_kp:
                        cv2.line(pose_visualization,
                               (int(start_kp["x"]), int(start_kp["y"])),
                               (int(end_kp["x"]), int(end_kp["y"])),
                               (255, 0, 0), 2)
                
                player_pose = {
                    "player_id": i,
                    "bbox": bbox,
                    "keypoints": processed_keypoints,
                    "total_keypoints": len(processed_keypoints)
                }
                
                pose_results["players"].append(player_pose)
        
        # Save pose visualization
        pose_viz_filename = f"pose_{frame_path.stem}.jpg"
        pose_viz_path = output_dir / pose_viz_filename
        cv2.imwrite(str(pose_viz_path), pose_visualization)
        
        # Save pose data
        pose_results["visualization_path"] = str(pose_viz_path)
        pose_results["total_players"] = len(pose_results["players"])
        
        pose_json_path = output_dir / f"pose_{frame_path.stem}.json"
        with open(pose_json_path, 'w') as f:
            json.dump(pose_results, f, indent=2)
        
        return pose_results
    
    def process_detection_directory(self, detections_dir, frames_dir, output_dir=None):
        """
        Process all detection files in a directory
        
        Args:
            detections_dir (str): Directory containing detection results
            frames_dir (str): Directory containing original frames
            output_dir (str): Output directory for pose results
            
        Returns:
            dict: Summary of all pose estimations
        """
        detections_dir = Path(detections_dir)
        frames_dir = Path(frames_dir)
        
        if output_dir is None:
            output_dir = POSE_DIR / detections_dir.name
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Get all detection files
        detection_files = sorted(detections_dir.glob("detection_*.json"))
        
        if not detection_files:
            raise ValueError(f"No detection files found in {detections_dir}")
        
        print(f"Processing {len(detection_files)} detection files for pose estimation...")
        
        all_pose_results = {}
        total_players_processed = 0
        
        with tqdm(detection_files, desc="Estimating poses") as pbar:
            for detection_file in pbar:
                try:
                    # Load detection data
                    with open(detection_file, 'r') as f:
                        detection_data = json.load(f)
                    
                    # Get corresponding frame
                    frame_path = detection_data["frame_path"]
                    if not Path(frame_path).exists():
                        frame_path = frames_dir / Path(frame_path).name
                    
                    pose_results = self.estimate_pose(frame_path, detection_data, output_dir)
                    all_pose_results[detection_file.stem] = pose_results
                    total_players_processed += pose_results["total_players"]
                    
                except Exception as e:
                    print(f"Error processing {detection_file}: {e}")
                    continue
        
        # Save summary
        summary = {
            "frames_processed": len(all_pose_results),
            "total_players_processed": total_players_processed,
            "average_players_per_frame": total_players_processed / len(all_pose_results) if all_pose_results else 0,
            "pose_results": all_pose_results
        }
        
        summary_path = output_dir / "pose_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"Pose estimation completed!")
        print(f"  Frames processed: {len(all_pose_results)}")
        print(f"  Total players processed: {total_players_processed}")
        print(f"  Average players per frame: {summary['average_players_per_frame']:.2f}")
        print(f"  Results saved to: {output_dir}")
        
        return summary

def estimate_poses_from_detections(detections_dir, frames_dir, output_dir=None):
    """
    Convenience function to estimate poses from detection directory
    
    Args:
        detections_dir (str): Directory containing detection results
        frames_dir (str): Directory containing original frames
        output_dir (str): Output directory for pose results
        
    Returns:
        dict: Pose estimation summary
    """
    estimator = PoseEstimator()
    return estimator.process_detection_directory(detections_dir, frames_dir, output_dir)

if __name__ == "__main__":
    # Test with detection results
    detections_dir = "output/detections/G7OKCvsDEN"
    frames_dir = "output/frames/G7OKCvsDEN"
    
    if Path(detections_dir).exists() and Path(frames_dir).exists():
        summary = estimate_poses_from_detections(detections_dir, frames_dir)
        print("Pose estimation completed successfully!")
    else:
        print(f"Detection or frames directory not found! Please run previous modules first.") 