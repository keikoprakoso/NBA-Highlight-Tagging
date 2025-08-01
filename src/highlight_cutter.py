"""
Highlight Cutter Module using MoviePy
Extracts highlight clips from original video based on action segments
"""

import json
from pathlib import Path
from tqdm import tqdm
from moviepy.editor import VideoFileClip
import sys
sys.path.append('..')
from config import HIGHLIGHT_CLIPS_DIR, HIGHLIGHT_PADDING_FRAMES, MIN_CLIP_DURATION, MAX_CLIP_DURATION

class HighlightCutter:
    def __init__(self, 
                 padding_frames=HIGHLIGHT_PADDING_FRAMES,
                 min_duration=MIN_CLIP_DURATION,
                 max_duration=MAX_CLIP_DURATION):
        """
        Initialize highlight cutter
        
        Args:
            padding_frames (int): Extra frames to include before/after action
            min_duration (float): Minimum clip duration in seconds
            max_duration (float): Maximum clip duration in seconds
        """
        self.padding_frames = padding_frames
        self.min_duration = min_duration
        self.max_duration = max_duration
        
        print(f"Highlight cutter initialized:")
        print(f"  Padding frames: {padding_frames}")
        print(f"  Min duration: {min_duration}s")
        print(f"  Max duration: {max_duration}s")
    
    def calculate_clip_timestamps(self, segment, fps, frame_timestamps):
        """
        Calculate start and end timestamps for a highlight clip
        
        Args:
            segment (dict): Action segment data
            fps (float): Video frame rate
            frame_timestamps (dict): Frame timestamp mapping
            
        Returns:
            tuple: (start_time, end_time) in seconds
        """
        # Get action start and end times
        action_start = segment["start_time"]
        action_end = segment["end_time"]
        
        # Calculate padding in seconds
        padding_seconds = self.padding_frames / fps
        
        # Calculate clip boundaries
        clip_start = max(0, action_start - padding_seconds)
        clip_end = action_end + padding_seconds
        
        # Ensure minimum duration
        if clip_end - clip_start < self.min_duration:
            # Extend the clip to meet minimum duration
            extension = (self.min_duration - (clip_end - clip_start)) / 2
            clip_start = max(0, clip_start - extension)
            clip_end = clip_end + extension
        
        # Ensure maximum duration
        if clip_end - clip_start > self.max_duration:
            # Center the clip around the action
            action_center = (action_start + action_end) / 2
            half_duration = self.max_duration / 2
            clip_start = max(0, action_center - half_duration)
            clip_end = action_center + half_duration
        
        return clip_start, clip_end
    
    def cut_highlight_clip(self, video_path, segment, output_dir, fps, frame_timestamps, clip_id):
        """
        Cut a single highlight clip from the video
        
        Args:
            video_path (str): Path to original video
            segment (dict): Action segment data
            output_dir (Path): Output directory for clips
            fps (float): Video frame rate
            frame_timestamps (dict): Frame timestamp mapping
            clip_id (int): Unique clip identifier
            
        Returns:
            dict: Clip information
        """
        # Calculate clip timestamps
        start_time, end_time = self.calculate_clip_timestamps(segment, fps, frame_timestamps)
        
        # Generate clip filename
        action_type = segment["action"]
        duration = end_time - start_time
        clip_filename = f"highlight_{clip_id:03d}_{action_type}_{start_time:.1f}s_to_{end_time:.1f}s.mp4"
        clip_path = output_dir / clip_filename
        
        try:
            # Load video and cut clip
            with VideoFileClip(video_path) as video:
                clip = video.subclip(start_time, end_time)
                clip.write_videofile(str(clip_path), 
                                   codec='libx264', 
                                   audio_codec='aac',
                                   verbose=False,
                                   logger=None)
            
            # Create clip metadata
            clip_info = {
                "clip_id": clip_id,
                "action_type": action_type,
                "start_time": start_time,
                "end_time": end_time,
                "duration": duration,
                "filename": clip_filename,
                "path": str(clip_path),
                "segment_data": segment,
                "confidence": segment.get("avg_confidence", 0.0)
            }
            
            return clip_info
            
        except Exception as e:
            print(f"Error cutting clip {clip_id}: {e}")
            return None
    
    def process_action_segments(self, video_path, segments_path, frame_metadata_path, output_dir=None):
        """
        Process action segments and create highlight clips
        
        Args:
            video_path (str): Path to original video
            segments_path (str): Path to action segments JSON file
            frame_metadata_path (str): Path to frame metadata file
            output_dir (str): Output directory for highlight clips
            
        Returns:
            dict: Highlight cutting summary
        """
        video_path = Path(video_path)
        segments_path = Path(segments_path)
        frame_metadata_path = Path(frame_metadata_path)
        
        if output_dir is None:
            output_dir = HIGHLIGHT_CLIPS_DIR / video_path.stem
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Load segments and metadata
        with open(segments_path, 'r') as f:
            segments = json.load(f)
        
        with open(frame_metadata_path, 'r') as f:
            frame_metadata = json.load(f)
        
        fps = frame_metadata["fps"]
        frame_timestamps = frame_metadata["frame_timestamps"]
        
        if not segments:
            print("No action segments found to process")
            return {"clips_created": 0, "clips": []}
        
        print(f"Processing {len(segments)} action segments for highlight clips...")
        
        clips_created = []
        successful_clips = 0
        
        with tqdm(segments, desc="Creating highlight clips") as pbar:
            for i, segment in enumerate(pbar):
                clip_info = self.cut_highlight_clip(
                    video_path, segment, output_dir, fps, frame_timestamps, i + 1
                )
                
                if clip_info:
                    clips_created.append(clip_info)
                    successful_clips += 1
                    pbar.set_postfix({
                        "Created": successful_clips,
                        "Action": segment["action"]
                    })
        
        # Create clips summary
        summary = {
            "video_path": str(video_path),
            "total_segments": len(segments),
            "clips_created": successful_clips,
            "clips_by_type": {},
            "clips": clips_created
        }
        
        # Count clips by type
        for clip in clips_created:
            action_type = clip["action_type"]
            if action_type not in summary["clips_by_type"]:
                summary["clips_by_type"][action_type] = 0
            summary["clips_by_type"][action_type] += 1
        
        # Save summary
        summary_path = output_dir / "highlight_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        # Save detailed clip information
        clips_path = output_dir / "highlight_clips.json"
        with open(clips_path, 'w') as f:
            json.dump(clips_created, f, indent=2)
        
        print(f"Highlight cutting completed!")
        print(f"  Segments processed: {len(segments)}")
        print(f"  Clips created: {successful_clips}")
        for action_type, count in summary["clips_by_type"].items():
            print(f"    {action_type}: {count}")
        print(f"  Clips saved to: {output_dir}")
        
        return summary
    
    def create_highlight_playlist(self, clips_dir, output_path=None):
        """
        Create a playlist file listing all highlight clips
        
        Args:
            clips_dir (str): Directory containing highlight clips
            output_path (str): Output path for playlist file
            
        Returns:
            str: Path to created playlist file
        """
        clips_dir = Path(clips_dir)
        
        if output_path is None:
            output_path = clips_dir / "highlight_playlist.txt"
        output_path = Path(output_path)
        
        # Get all MP4 files
        clip_files = sorted(clips_dir.glob("highlight_*.mp4"))
        
        with open(output_path, 'w') as f:
            f.write("Basketball Highlight Clips Playlist\n")
            f.write("=" * 40 + "\n\n")
            
            for i, clip_file in enumerate(clip_files, 1):
                f.write(f"{i:2d}. {clip_file.name}\n")
        
        print(f"Playlist created: {output_path}")
        return str(output_path)

def create_highlight_clips(video_path, segments_path, frame_metadata_path, output_dir=None):
    """
    Convenience function to create highlight clips
    
    Args:
        video_path (str): Path to original video
        segments_path (str): Path to action segments JSON file
        frame_metadata_path (str): Path to frame metadata file
        output_dir (str): Output directory for highlight clips
        
    Returns:
        dict: Highlight cutting summary
    """
    cutter = HighlightCutter()
    return cutter.process_action_segments(video_path, segments_path, frame_metadata_path, output_dir)

if __name__ == "__main__":
    # Test with action segments
    video_path = "G7OKCvsDEN.mp4"
    segments_path = "output/action_classifications/action_segments.json"
    frame_metadata_path = "output/frames/G7OKCvsDEN/frame_metadata.json"
    
    if (Path(video_path).exists() and 
        Path(segments_path).exists() and 
        Path(frame_metadata_path).exists()):
        summary = create_highlight_clips(video_path, segments_path, frame_metadata_path)
        print("Highlight cutting completed successfully!")
    else:
        print(f"Required files not found! Please run previous modules first.")
        print(f"  Video: {Path(video_path).exists()}")
        print(f"  Segments: {Path(segments_path).exists()}")
        print(f"  Metadata: {Path(frame_metadata_path).exists()}") 