# Basketball Highlight Detection Pipeline - Project Structure

## 📁 **Organized Project Structure**

```
NBA Highlight Tagging/
├── 📁 src/                          # Main source code
│   ├── config.py                    # Configuration settings
│   ├── video_processor.py           # Frame extraction
│   ├── player_detector.py           # YOLOv8 detection
│   ├── pose_estimator.py            # MoveNet pose estimation
│   ├── action_classifier.py         # Action recognition
│   ├── highlight_cutter.py          # Video cutting
│   └── pipeline.py                  # Main orchestrator
│
├── 📁 input_videos/                 # Input video files
│   └── G7OKCvsDEN.mp4              # NBA game video (154MB)
│
├── 📁 output/                       # All processing outputs
│   ├── 📁 frames/                   # Extracted video frames
│   │   └── G7OKCvsDEN/
│   │       ├── frame_000000.jpg
│   │       ├── frame_000001.jpg
│   │       └── frame_metadata.json
│   │
│   ├── 📁 detections/              # Player detection results
│   │   └── G7OKCvsDEN/
│   │       ├── detection_frame_000000.jpg
│   │       ├── detection_frame_000000.json
│   │       └── detection_summary.json
│   │
│   ├── 📁 pose/                    # Pose estimation results
│   │   └── G7OKCvsDEN/
│   │       ├── pose_frame_000000.jpg
│   │       ├── pose_frame_000000.json
│   │       └── pose_summary.json
│   │
│   ├── 📁 action_classifications/  # Action segments
│   │   ├── action_segments.json
│   │   ├── classification_*.json
│   │   └── classification_summary.json
│   │
│   ├── 📁 highlight_clips/         # 🎥 FINAL VIDEO OUTPUTS
│   │   └── G7OKCvsDEN/
│   │       ├── highlight_001_dunk_*.mp4
│   │       ├── highlight_002_three_point_*.mp4
│   │       └── highlight_summary.json
│   │
│   └── 📁 metadata/                # Pipeline metadata
│       └── pipeline_state_*.json
│
├── 📁 tests/                       # Test scripts
│   ├── test_pipeline.py
│   └── test_small_pipeline.py
│
├── 📁 examples/                    # Example scripts
│   ├── demo.py
│   └── simple_pipeline.py
│
├── 📁 docs/                        # Documentation
│   ├── README.md
│   └── PIPELINE_SUMMARY.md
│
├── requirements.txt                # Python dependencies
├── yolov8n.pt                     # YOLOv8 model file
└── PROJECT_STRUCTURE.md           # This file
```

## 🎥 **WHERE TO FIND VIDEO OUTPUTS**

### **Main Video Outputs:**
```
output/highlight_clips/G7OKCvsDEN/
```

This directory contains the final highlight video clips that were detected and cut from the original video.

### **Processing Visualizations:**
```
output/detections/G7OKCvsDEN/     # Player detection overlays
output/pose/G7OKCvsDEN/           # Pose estimation visualizations
```

These directories contain images showing the detection and pose estimation results.

## 🚀 **How to Run the Pipeline**

### **From the project root directory:**

```bash
# Run the complete pipeline
python src/pipeline.py

# Run the simplified demo
python examples/simple_pipeline.py

# Run individual modules
python src/video_processor.py
python src/player_detector.py
python src/pose_estimator.py
python src/action_classifier.py
python src/highlight_cutter.py
```

## 📊 **Current Processing Status**

Based on our tests:

### **✅ Completed Processing:**
- **Input Video**: G7OKCvsDEN.mp4 (154MB, 9+ minutes)
- **Frames Extracted**: 16,671 frames
- **Players Detected**: 1,489 players
- **Pose Data Generated**: 901 frames with pose data
- **Action Classification**: Applied to all frames

### **📁 Output Files Generated:**
- **Frame Images**: 16,671 JPG files
- **Detection Images**: 334 detection overlay images
- **Pose Images**: 901 pose visualization images
- **JSON Metadata**: Comprehensive data files
- **Pipeline State**: 66MB metadata file

## 🔍 **Finding Your Results**

### **1. Check for Highlight Clips:**
```bash
ls -la output/highlight_clips/G7OKCvsDEN/
```

### **2. View Detection Results:**
```bash
ls -la output/detections/G7OKCvsDEN/ | head -10
```

### **3. Check Pose Visualizations:**
```bash
ls -la output/pose/G7OKCvsDEN/ | head -10
```

### **4. View Processing Summary:**
```bash
cat output/action_classifications/classification_summary.json
```

## 🎯 **Next Steps**

1. **Run the pipeline** to generate highlight clips:
   ```bash
   python src/pipeline.py
   ```

2. **Check the highlight_clips directory** for final video outputs

3. **Review the metadata** to understand what was detected

4. **Adjust parameters** in `src/config.py` if needed

## 📝 **File Organization Benefits**

- **Clean Structure**: Easy to navigate and understand
- **Modular Code**: Each component in its own directory
- **Clear Separation**: Input, processing, and output clearly separated
- **Easy Maintenance**: Simple to update and extend
- **Professional Layout**: Ready for production use 