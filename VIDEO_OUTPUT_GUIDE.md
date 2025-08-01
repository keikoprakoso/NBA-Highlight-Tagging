# 🎥 Video Output Guide - Where to Find Your Basketball Highlights

## 📁 **ORGANIZED PROJECT STRUCTURE**

Your project is now properly organized with a clean, professional structure:

```
NBA Highlight Tagging/
├── 📁 src/                          # Main pipeline code
│   ├── config.py                    # Configuration settings
│   ├── video_processor.py           # Frame extraction
│   ├── player_detector.py           # YOLOv8 detection
│   ├── pose_estimator.py            # MoveNet pose estimation
│   ├── action_classifier.py         # Action recognition
│   ├── highlight_cutter.py          # Video cutting
│   └── pipeline.py                  # Main orchestrator
│
├── 📁 input_videos/                 # Your input videos
│   └── G7OKCvsDEN.mp4              # NBA game video (154MB)
│
├── 📁 output/                       # 🎯 ALL PROCESSING OUTPUTS
│   ├── 📁 frames/                   # Extracted video frames
│   ├── 📁 detections/              # Player detection results
│   ├── 📁 pose/                    # Pose estimation results
│   ├── 📁 action_classifications/  # Action segments
│   ├── 📁 highlight_clips/         # 🎥 FINAL VIDEO OUTPUTS
│   └── 📁 metadata/                # Pipeline metadata
│
├── 📁 tests/                       # Test scripts
├── 📁 examples/                    # Example scripts
├── 📁 docs/                        # Documentation
├── requirements.txt                # Dependencies
└── yolov8n.pt                     # YOLOv8 model
```

## 🎥 **WHERE TO FIND VIDEO OUTPUTS**

### **1. Main Highlight Video Clips**
```
output/highlight_clips/G7OKCvsDEN/
```
This directory contains the final highlight video clips (MP4 files) that were detected and cut from the original video.

### **2. Processing Visualizations**
```
output/detections/G7OKCvsDEN/     # Player detection overlays (JPG)
output/pose/G7OKCvsDEN/           # Pose estimation visualizations (JPG)
```
These directories contain images showing the detection and pose estimation results.

### **3. Metadata and Data Files**
```
output/action_classifications/     # Action segments (JSON)
output/metadata/                   # Pipeline state (JSON)
```

## 🔍 **CURRENT STATUS CHECK**

Let me check what's currently available:

### **✅ What's Already Processed:**
- **Input Video**: G7OKCvsDEN.mp4 (154MB, 9+ minutes)
- **Frames Extracted**: 16,671 frames
- **Players Detected**: 1,489 players
- **Pose Data Generated**: 901 frames with pose data
- **Action Classification**: Applied to all frames

### **❌ What's Missing:**
- **Highlight Video Clips**: No clips generated yet
- **Action Segments**: Empty (no actions detected)

## 🚀 **HOW TO GENERATE HIGHLIGHT VIDEOS**

### **Step 1: Run the Complete Pipeline**
```bash
# From the project root directory
python src/pipeline.py
```

### **Step 2: Check for Generated Clips**
```bash
# Check if highlight clips were created
ls -la output/highlight_clips/G7OKCvsDEN/
```

### **Step 3: View the Results**
```bash
# List all generated files
ls -la output/highlight_clips/G7OKCvsDEN/*.mp4
```

## 🎯 **WHY NO HIGHLIGHTS YET?**

The pipeline processed the video but didn't generate highlight clips because:

1. **No Action Segments Detected**: The action classification found 0 action segments
2. **Threshold Too High**: The detection thresholds might be too strict
3. **Mock Data Used**: The simplified pipeline used mock pose data

## 🔧 **HOW TO FIX AND GENERATE HIGHLIGHTS**

### **Option 1: Adjust Detection Thresholds**
Edit `src/config.py` to lower the thresholds:

```python
# Make detection more sensitive
DUNK_WRIST_HEIGHT_THRESHOLD = 0.5  # Lower from 0.7
THREE_POINT_WRIST_HEIGHT_THRESHOLD = 0.4  # Lower from 0.6
```

### **Option 2: Run with Real Pose Data**
```bash
# Run the full pipeline with real pose estimation
python src/pipeline.py
```

### **Option 3: Use Simplified Pipeline with Better Mock Data**
```bash
# Run the simplified demo
python examples/simple_pipeline.py
```

## 📊 **VIEWING YOUR CURRENT RESULTS**

### **1. Check Detection Images**
```bash
# View player detection overlays
ls -la output/detections/G7OKCvsDEN/ | head -10
```

### **2. Check Pose Visualizations**
```bash
# View pose estimation results
ls -la output/pose/G7OKCvsDEN/ | head -10
```

### **3. Check Action Classification**
```bash
# View action classification results
cat output/action_classifications/classification_summary.json
```

## 🎬 **EXPECTED VIDEO OUTPUTS**

When the pipeline successfully detects actions, you'll find:

```
output/highlight_clips/G7OKCvsDEN/
├── highlight_001_dunk_0.5s_to_2.3s.mp4
├── highlight_002_three_point_15.2s_to_17.8s.mp4
├── highlight_003_dunk_45.1s_to_47.6s.mp4
└── highlight_summary.json
```

## 🚀 **QUICK START TO GENERATE HIGHLIGHTS**

1. **Run the pipeline**:
   ```bash
   python src/pipeline.py
   ```

2. **Check for clips**:
   ```bash
   ls -la output/highlight_clips/G7OKCvsDEN/
   ```

3. **If no clips, adjust thresholds**:
   ```bash
   # Edit src/config.py to lower thresholds
   # Then run again
   python src/pipeline.py
   ```

## 📝 **TROUBLESHOOTING**

### **No Highlight Clips Generated?**
1. Check if action segments exist:
   ```bash
   cat output/action_classifications/action_segments.json
   ```

2. If empty, lower detection thresholds in `src/config.py`

3. Run the pipeline again:
   ```bash
   python src/pipeline.py
   ```

### **Want to See Processing Results?**
1. **Detection Images**: `output/detections/G7OKCvsDEN/`
2. **Pose Images**: `output/pose/G7OKCvsDEN/`
3. **Metadata**: `output/metadata/pipeline_state_*.json`

## 🎉 **SUCCESS INDICATORS**

You'll know the pipeline worked when you see:
- ✅ MP4 files in `output/highlight_clips/G7OKCvsDEN/`
- ✅ Action segments in `output/action_classifications/action_segments.json`
- ✅ Processing summary showing clips created

## 📞 **NEXT STEPS**

1. **Run the pipeline** to generate highlight clips
2. **Check the output directories** for your video files
3. **Adjust parameters** if needed for better detection
4. **Enjoy your basketball highlights!** 🏀

---

**Ready to generate highlights? Run:**
```bash
python src/pipeline.py
``` 