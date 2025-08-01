"""
Video Frame Extraction Module
Extracts frames from video files using OpenCV
"""

import cv2
import os
from pathlib import Path
from tqdm import tqdm
import json
import sys
sys.path.append('..')
from config import FRAMES_DIR, FRAME_RATE, FRAME_SAMPLE_RATE

class VideoProcessor:
    def __init__(self, input_video_path, output_dir=None):
        """
        Initialize video processor
        
        Args:
            input_video_path (str): Path to input video file
            output_dir (str): Directory to save extracted frames
        """
        self.input_video_path = Path(input_video_path)
        self.output_dir = Path(output_dir) if output_dir else FRAMES_DIR / self.input_video_path.stem
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Video properties
        self.cap = cv2.VideoCapture(str(self.input_video_path))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        print(f"Video properties:")
        print(f"  FPS: {self.fps}")
        print(f"  Frame count: {self.frame_count}")
        print(f"  Resolution: {self.width}x{self.height}")
        print(f"  Duration: {self.frame_count/self.fps:.2f} seconds")
    
    def extract_frames(self, sample_rate=FRAME_SAMPLE_RATE):
        """
        Extract frames from video
        
        Args:
            sample_rate (int): Extract every Nth frame
            
        Returns:
            dict: Metadata about extracted frames
        """
        print(f"Extracting frames with sample rate {sample_rate}...")
        
        frame_metadata = {
            "video_path": str(self.input_video_path),
            "fps": self.fps,
            "total_frames": self.frame_count,
            "sample_rate": sample_rate,
            "extracted_frames": [],
            "frame_timestamps": {}
        }
        
        frame_idx = 0
        extracted_count = 0
        
        with tqdm(total=self.frame_count//sample_rate, desc="Extracting frames") as pbar:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    break
                
                # Extract every Nth frame based on sample rate
                if frame_idx % sample_rate == 0:
                    # Calculate timestamp
                    timestamp = frame_idx / self.fps
                    
                    # Save frame
                    frame_filename = f"frame_{extracted_count:06d}.jpg"
                    frame_path = self.output_dir / frame_filename
                    cv2.imwrite(str(frame_path), frame)
                    
                    # Store metadata
                    frame_metadata["extracted_frames"].append({
                        "frame_number": frame_idx,
                        "extracted_number": extracted_count,
                        "filename": frame_filename,
                        "timestamp": timestamp,
                        "path": str(frame_path)
                    })
                    
                    frame_metadata["frame_timestamps"][frame_idx] = timestamp
                    extracted_count += 1
                    pbar.update(1)
                
                frame_idx += 1
        
        self.cap.release()
        
        # Save metadata
        metadata_path = self.output_dir / "frame_metadata.json"
        with open(metadata_path, 'w') as f:
            json.dump(frame_metadata, f, indent=2)
        
        print(f"Extracted {extracted_count} frames to {self.output_dir}")
        print(f"Frame metadata saved to {metadata_path}")
        
        return frame_metadata
    
    def get_frame_paths(self):
        """Get list of all extracted frame paths"""
        frame_files = sorted(self.output_dir.glob("frame_*.jpg"))
        return [str(f) for f in frame_files]
    
    def cleanup(self):
        """Clean up video capture object"""
        if hasattr(self, 'cap'):
            self.cap.release()

def extract_frames_from_video(video_path, output_dir=None, sample_rate=FRAME_SAMPLE_RATE):
    """
    Convenience function to extract frames from a video
    
    Args:
        video_path (str): Path to video file
        output_dir (str): Output directory for frames
        sample_rate (int): Frame sampling rate
        
    Returns:
        dict: Frame metadata
    """
    processor = VideoProcessor(video_path, output_dir)
    try:
        metadata = processor.extract_frames(sample_rate)
        return metadata
    finally:
        processor.cleanup()

if __name__ == "__main__":
    # Test with the provided video
    video_path = "G7OKCvsDEN.mp4"
    if os.path.exists(video_path):
        metadata = extract_frames_from_video(video_path)
        print("Frame extraction completed successfully!")
    else:
        print(f"Video file {video_path} not found!") 