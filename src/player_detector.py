"""
Player Detection Module using YOLOv8
Detects basketball players in video frames
"""

import cv2
import numpy as np
from pathlib import Path
import json
from tqdm import tqdm
from ultralytics import YOLO
import sys
sys.path.append('..')
from config import DETECTIONS_DIR, YOLO_MODEL, CONFIDENCE_THRESHOLD, CLASS_NAMES

class PlayerDetector:
    def __init__(self, model_path=YOLO_MODEL, confidence_threshold=CONFIDENCE_THRESHOLD):
        """
        Initialize player detector
        
        Args:
            model_path (str): Path to YOLO model
            confidence_threshold (float): Detection confidence threshold
        """
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold
        print(f"Loaded YOLO model: {model_path}")
    
    def detect_players(self, frame_path, output_dir=None):
        """
        Detect players in a single frame
        
        Args:
            frame_path (str): Path to input frame
            output_dir (str): Directory to save detection results
            
        Returns:
            dict: Detection results
        """
        frame_path = Path(frame_path)
        
        # Create output directory
        if output_dir is None:
            output_dir = DETECTIONS_DIR / frame_path.parent.name
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Load frame
        frame = cv2.imread(str(frame_path))
        if frame is None:
            raise ValueError(f"Could not load frame: {frame_path}")
        
        # Run detection
        results = self.model(frame, conf=self.confidence_threshold, verbose=False)
        
        # Process results
        detections = []
        detection_image = frame.copy()
        
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    # Get box coordinates
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = box.conf[0].cpu().numpy()
                    class_id = int(box.cls[0].cpu().numpy())
                    class_name = self.model.names[class_id]
                    
                    # Only process person detections
                    if class_name == "person":
                        detection = {
                            "bbox": [float(x1), float(y1), float(x2), float(y2)],
                            "confidence": float(confidence),
                            "class_id": class_id,
                            "class_name": class_name
                        }
                        detections.append(detection)
                        
                        # Draw bounding box
                        cv2.rectangle(detection_image, 
                                    (int(x1), int(y1)), (int(x2), int(y2)), 
                                    (0, 255, 0), 2)
                        
                        # Add label
                        label = f"{class_name}: {confidence:.2f}"
                        cv2.putText(detection_image, label, 
                                  (int(x1), int(y1) - 10), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # Save detection image
        detection_filename = f"detection_{frame_path.stem}.jpg"
        detection_path = output_dir / detection_filename
        cv2.imwrite(str(detection_path), detection_image)
        
        # Save detection data
        detection_data = {
            "frame_path": str(frame_path),
            "detection_image_path": str(detection_path),
            "detections": detections,
            "total_players": len(detections)
        }
        
        detection_json_path = output_dir / f"detection_{frame_path.stem}.json"
        with open(detection_json_path, 'w') as f:
            json.dump(detection_data, f, indent=2)
        
        return detection_data
    
    def process_frame_directory(self, frames_dir, output_dir=None):
        """
        Process all frames in a directory
        
        Args:
            frames_dir (str): Directory containing frames
            output_dir (str): Output directory for detections
            
        Returns:
            dict: Summary of all detections
        """
        frames_dir = Path(frames_dir)
        if output_dir is None:
            output_dir = DETECTIONS_DIR / frames_dir.name
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Get all frame files
        frame_files = sorted(frames_dir.glob("frame_*.jpg"))
        
        if not frame_files:
            raise ValueError(f"No frame files found in {frames_dir}")
        
        print(f"Processing {len(frame_files)} frames for player detection...")
        
        all_detections = {}
        total_players_detected = 0
        
        with tqdm(frame_files, desc="Detecting players") as pbar:
            for frame_file in pbar:
                try:
                    detection_data = self.detect_players(frame_file, output_dir)
                    all_detections[frame_file.stem] = detection_data
                    total_players_detected += detection_data["total_players"]
                except Exception as e:
                    print(f"Error processing {frame_file}: {e}")
                    continue
        
        # Save summary
        summary = {
            "frames_processed": len(all_detections),
            "total_players_detected": total_players_detected,
            "average_players_per_frame": total_players_detected / len(all_detections) if all_detections else 0,
            "detection_results": all_detections
        }
        
        summary_path = output_dir / "detection_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"Player detection completed!")
        print(f"  Frames processed: {len(all_detections)}")
        print(f"  Total players detected: {total_players_detected}")
        print(f"  Average players per frame: {summary['average_players_per_frame']:.2f}")
        print(f"  Results saved to: {output_dir}")
        
        return summary

def detect_players_in_frames(frames_dir, output_dir=None):
    """
    Convenience function to detect players in frame directory
    
    Args:
        frames_dir (str): Directory containing frames
        output_dir (str): Output directory for detections
        
    Returns:
        dict: Detection summary
    """
    detector = PlayerDetector()
    return detector.process_frame_directory(frames_dir, output_dir)

if __name__ == "__main__":
    # Test with extracted frames
    frames_dir = "output/frames/G7OKCvsDEN"
    if Path(frames_dir).exists():
        summary = detect_players_in_frames(frames_dir)
        print("Player detection completed successfully!")
    else:
        print(f"Frames directory {frames_dir} not found! Please run video_processor.py first.") 