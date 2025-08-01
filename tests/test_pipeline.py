"""
Test script for the Basketball Highlight Detection Pipeline
Runs a quick test to verify all modules work correctly
"""

import os
import sys
from pathlib import Path

def test_imports():
    """Test that all modules can be imported"""
    print("Testing module imports...")
    
    try:
        from config import create_directories
        print("✓ config.py imported successfully")
    except ImportError as e:
        print(f"✗ config.py import failed: {e}")
        return False
    
    try:
        from video_processor import VideoProcessor
        print("✓ video_processor.py imported successfully")
    except ImportError as e:
        print(f"✗ video_processor.py import failed: {e}")
        return False
    
    try:
        from player_detector import PlayerDetector
        print("✓ player_detector.py imported successfully")
    except ImportError as e:
        print(f"✗ player_detector.py import failed: {e}")
        return False
    
    try:
        from pose_estimator import PoseEstimator
        print("✓ pose_estimator.py imported successfully")
    except ImportError as e:
        print(f"✗ pose_estimator.py import failed: {e}")
        return False
    
    try:
        from action_classifier import ActionClassifier
        print("✓ action_classifier.py imported successfully")
    except ImportError as e:
        print(f"✗ action_classifier.py import failed: {e}")
        return False
    
    try:
        from highlight_cutter import HighlightCutter
        print("✓ highlight_cutter.py imported successfully")
    except ImportError as e:
        print(f"✗ highlight_cutter.py import failed: {e}")
        return False
    
    try:
        from pipeline import BasketballHighlightPipeline
        print("✓ pipeline.py imported successfully")
    except ImportError as e:
        print(f"✗ pipeline.py import failed: {e}")
        return False
    
    return True

def test_video_exists():
    """Test that the video file exists"""
    print("\nTesting video file...")
    
    video_path = "G7OKCvsDEN.mp4"
    if os.path.exists(video_path):
        file_size = os.path.getsize(video_path) / (1024 * 1024)  # MB
        print(f"✓ Video file found: {video_path} ({file_size:.1f} MB)")
        return True
    else:
        print(f"✗ Video file not found: {video_path}")
        return False

def test_directories():
    """Test that output directories exist"""
    print("\nTesting output directories...")
    
    directories = [
        "output",
        "output/frames",
        "output/detections", 
        "output/pose",
        "output/highlight_clips",
        "output/metadata"
    ]
    
    all_exist = True
    for directory in directories:
        if os.path.exists(directory):
            print(f"✓ Directory exists: {directory}")
        else:
            print(f"✗ Directory missing: {directory}")
            all_exist = False
    
    return all_exist

def test_small_pipeline():
    """Test the pipeline with a small sample"""
    print("\nTesting small pipeline sample...")
    
    try:
        from pipeline import run_pipeline
        
        # Run pipeline
        print("Starting pipeline test...")
        results = run_pipeline("G7OKCvsDEN.mp4")
        
        if results and "errors" in results and len(results["errors"]) == 0:
            print("✓ Pipeline completed successfully!")
            return True
        else:
            print("✗ Pipeline failed or had errors")
            if results and "errors" in results:
                for error in results["errors"]:
                    print(f"  Error: {error}")
            return False
            
    except Exception as e:
        print(f"✗ Pipeline test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("Basketball Highlight Detection Pipeline - Test Suite")
    print("=" * 60)
    
    # Test 1: Module imports
    if not test_imports():
        print("\n❌ Import tests failed. Please check dependencies.")
        return False
    
    # Test 2: Video file
    if not test_video_exists():
        print("\n❌ Video file test failed. Please ensure G7OKCvsDEN.mp4 is present.")
        return False
    
    # Test 3: Directories
    if not test_directories():
        print("\n❌ Directory tests failed. Please run config.py first.")
        return False
    
    # Test 4: Small pipeline
    print("\n" + "=" * 60)
    print("Running full pipeline test (this may take several minutes)...")
    print("=" * 60)
    
    if test_small_pipeline():
        print("\n🎉 All tests passed! Pipeline is working correctly.")
        return True
    else:
        print("\n❌ Pipeline test failed. Check the error messages above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 