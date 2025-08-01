"""
Main Pipeline Orchestrator
Runs the complete basketball highlight detection pipeline
"""

import os
import json
import time
from pathlib import Path
from datetime import datetime

# Import all pipeline modules
import sys
sys.path.append('..')
from config import create_directories
from video_processor import extract_frames_from_video
from player_detector import detect_players_in_frames
from pose_estimator import estimate_poses_from_detections
from action_classifier import classify_actions_from_poses
from highlight_cutter import create_highlight_clips

class BasketballHighlightPipeline:
    def __init__(self, video_path, output_dir=None):
        """
        Initialize the pipeline
        
        Args:
            video_path (str): Path to input video file
            output_dir (str): Base output directory
        """
        self.video_path = Path(video_path)
        self.video_name = self.video_path.stem
        
        if output_dir is None:
            self.output_dir = Path("output")
        else:
            self.output_dir = Path(output_dir)
        
        # Pipeline state
        self.pipeline_state = {
            "video_path": str(self.video_path),
            "video_name": self.video_name,
            "start_time": None,
            "end_time": None,
            "steps_completed": [],
            "errors": [],
            "results": {}
        }
        
        print(f"Basketball Highlight Pipeline initialized")
        print(f"  Video: {self.video_path}")
        print(f"  Output: {self.output_dir}")
    
    def run_step(self, step_name, step_function, *args, **kwargs):
        """
        Run a pipeline step with error handling and logging
        
        Args:
            step_name (str): Name of the step
            step_function (function): Function to execute
            *args, **kwargs: Arguments for the step function
            
        Returns:
            dict: Step results or None if failed
        """
        print(f"\n{'='*60}")
        print(f"Running Step: {step_name}")
        print(f"{'='*60}")
        
        step_start = time.time()
        
        try:
            result = step_function(*args, **kwargs)
            step_duration = time.time() - step_start
            
            self.pipeline_state["steps_completed"].append({
                "step": step_name,
                "duration": step_duration,
                "status": "success",
                "result": result
            })
            
            print(f"✓ {step_name} completed successfully in {step_duration:.2f}s")
            return result
            
        except Exception as e:
            step_duration = time.time() - step_start
            error_msg = f"Error in {step_name}: {str(e)}"
            
            self.pipeline_state["errors"].append({
                "step": step_name,
                "error": str(e),
                "duration": step_duration
            })
            
            print(f"✗ {step_name} failed after {step_duration:.2f}s")
            print(f"  Error: {e}")
            
            return None
    
    def run_pipeline(self):
        """
        Run the complete pipeline
        
        Returns:
            dict: Pipeline results
        """
        print(f"\n{'='*80}")
        print(f"Starting Basketball Highlight Detection Pipeline")
        print(f"Video: {self.video_path}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*80}")
        
        self.pipeline_state["start_time"] = datetime.now().isoformat()
        
        # Step 1: Create directories
        self.run_step("Directory Setup", create_directories)
        
        # Step 2: Extract frames
        frames_dir = self.output_dir / "frames" / self.video_name
        frame_metadata = self.run_step(
            "Frame Extraction",
            extract_frames_from_video,
            self.video_path,
            frames_dir
        )
        
        if frame_metadata is None:
            return self.pipeline_state
        
        # Step 3: Player detection
        detections_dir = self.output_dir / "detections" / self.video_name
        detection_summary = self.run_step(
            "Player Detection",
            detect_players_in_frames,
            frames_dir,
            detections_dir
        )
        
        if detection_summary is None:
            return self.pipeline_state
        
        # Step 4: Pose estimation
        pose_dir = self.output_dir / "pose" / self.video_name
        pose_summary = self.run_step(
            "Pose Estimation",
            estimate_poses_from_detections,
            detections_dir,
            frames_dir,
            pose_dir
        )
        
        if pose_summary is None:
            return self.pipeline_state
        
        # Step 5: Action classification
        classification_dir = self.output_dir / "action_classifications"
        frame_metadata_path = frames_dir / "frame_metadata.json"
        classification_summary = self.run_step(
            "Action Classification",
            classify_actions_from_poses,
            pose_dir,
            frame_metadata_path,
            classification_dir
        )
        
        if classification_summary is None:
            return self.pipeline_state
        
        # Step 6: Highlight cutting
        segments_path = classification_dir / "action_segments.json"
        highlight_dir = self.output_dir / "highlight_clips" / self.video_name
        highlight_summary = self.run_step(
            "Highlight Cutting",
            create_highlight_clips,
            self.video_path,
            segments_path,
            frame_metadata_path,
            highlight_dir
        )
        
        if highlight_summary is None:
            return self.pipeline_state
        
        # Pipeline completed successfully
        self.pipeline_state["end_time"] = datetime.now().isoformat()
        self.pipeline_state["results"] = {
            "frame_metadata": frame_metadata,
            "detection_summary": detection_summary,
            "pose_summary": pose_summary,
            "classification_summary": classification_summary,
            "highlight_summary": highlight_summary
        }
        
        # Save pipeline state
        self.save_pipeline_state()
        
        # Print final summary
        self.print_final_summary()
        
        return self.pipeline_state
    
    def save_pipeline_state(self):
        """Save pipeline state to JSON file"""
        state_path = self.output_dir / f"pipeline_state_{self.video_name}.json"
        with open(state_path, 'w') as f:
            json.dump(self.pipeline_state, f, indent=2)
        print(f"\nPipeline state saved to: {state_path}")
    
    def print_final_summary(self):
        """Print final pipeline summary"""
        print(f"\n{'='*80}")
        print(f"Pipeline Execution Summary")
        print(f"{'='*80}")
        
        # Calculate total duration
        if self.pipeline_state["start_time"] and self.pipeline_state["end_time"]:
            start = datetime.fromisoformat(self.pipeline_state["start_time"])
            end = datetime.fromisoformat(self.pipeline_state["end_time"])
            total_duration = (end - start).total_seconds()
            print(f"Total Duration: {total_duration:.2f}s")
        
        # Print step results
        print(f"\nSteps Completed:")
        for step in self.pipeline_state["steps_completed"]:
            print(f"  ✓ {step['step']}: {step['duration']:.2f}s")
        
        # Print errors if any
        if self.pipeline_state["errors"]:
            print(f"\nErrors:")
            for error in self.pipeline_state["errors"]:
                print(f"  ✗ {error['step']}: {error['error']}")
        
        # Print final results
        if "highlight_summary" in self.pipeline_state["results"]:
            highlight_summary = self.pipeline_state["results"]["highlight_summary"]
            print(f"\nFinal Results:")
            print(f"  Clips Created: {highlight_summary.get('clips_created', 0)}")
            for action_type, count in highlight_summary.get('clips_by_type', {}).items():
                print(f"    {action_type}: {count}")
        
        print(f"\nOutput Directory: {self.output_dir}")
        print(f"{'='*80}")

def run_pipeline(video_path, output_dir=None):
    """
    Convenience function to run the complete pipeline
    
    Args:
        video_path (str): Path to input video file
        output_dir (str): Base output directory
        
    Returns:
        dict: Pipeline results
    """
    pipeline = BasketballHighlightPipeline(video_path, output_dir)
    return pipeline.run_pipeline()

if __name__ == "__main__":
    # Run pipeline with the provided video
    video_path = "G7OKCvsDEN.mp4"
    
    if os.path.exists(video_path):
        results = run_pipeline(video_path)
        print("\nPipeline execution completed!")
    else:
        print(f"Video file {video_path} not found!")
        print("Please ensure the video file is in the current directory.") 