# Basketball Highlight Detection Pipeline

An advanced, fully offline computer vision pipeline that automatically extracts structured basketball game highlights from raw NBA broadcast footage. This system combines multiple modern CV techniques to detect high-impact actions such as dunks and three-point shots, emulating how a human video analyst might watch a game and identify key moments.

## 🏀 Features

- **Fully Offline**: No external dependencies or cloud services required
- **Modular Architecture**: Each component can be debugged, improved, or replaced independently
- **Multi-Stage Processing**: Frame extraction → Player detection → Pose estimation → Action classification → Highlight cutting
- **Rule-Based Action Recognition**: Interpretable logic for detecting dunks and three-point shots
- **Structured Output**: Both video clips and metadata for further processing
- **Reproducible**: Versioned outputs with clear data organization

## 🏗️ Architecture

The pipeline consists of six main modules:

1. **Video Processor** (`video_processor.py`): Extracts frames from MP4 videos using OpenCV
2. **Player Detector** (`player_detector.py`): Uses YOLOv8 to detect basketball players in frames
3. **Pose Estimator** (`pose_estimator.py`): Estimates human pose keypoints using TensorFlow MoveNet
4. **Action Classifier** (`action_classifier.py`): Rule-based classification of basketball actions
5. **Highlight Cutter** (`highlight_cutter.py`): Creates highlight clips using MoviePy
6. **Pipeline Orchestrator** (`pipeline.py`): Coordinates all modules and manages execution

## 📁 Project Structure

```
NBA Highlight Tagging/
├── config.py                 # Configuration and parameters
├── video_processor.py        # Frame extraction module
├── player_detector.py        # YOLOv8 player detection
├── pose_estimator.py         # MoveNet pose estimation
├── action_classifier.py      # Rule-based action classification
├── highlight_cutter.py       # Video clip creation
├── pipeline.py              # Main pipeline orchestrator
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── G7OKCvsDEN.mp4          # Input video file
└── output/                 # Generated outputs
    ├── frames/             # Extracted video frames
    ├── detections/         # Player detection results
    ├── pose/              # Pose estimation results
    ├── action_classifications/  # Action classification results
    ├── highlight_clips/   # Final highlight videos
    └── metadata/          # Pipeline metadata
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Complete Pipeline

```bash
python pipeline.py
```

This will process the `G7OKCvsDEN.mp4` file and generate highlight clips in the `output/highlight_clips/` directory.

### 3. Run Individual Modules

You can also run each module independently for testing or debugging:

```bash
# Extract frames
python video_processor.py

# Detect players
python player_detector.py

# Estimate poses
python pose_estimator.py

# Classify actions
python action_classifier.py

# Create highlight clips
python highlight_cutter.py
```

## ⚙️ Configuration

All pipeline parameters are centralized in `config.py`:

- **Video Processing**: Frame rate, sampling rate
- **Detection**: YOLO model size, confidence thresholds
- **Pose Estimation**: Model selection, confidence thresholds
- **Action Classification**: Height thresholds for dunks and three-point shots
- **Highlight Cutting**: Clip duration limits, padding frames

## 🎯 Action Detection Logic

### Dunk Detection
- Detects when player wrists are positioned significantly above nose level
- Requires both wrists to be elevated relative to the player's head
- Configurable height threshold for sensitivity

### Three-Point Shot Detection
- Detects when player wrists are elevated above hip level
- Indicates shooting motion from distance
- Can be enhanced with court line detection for better accuracy

## 📊 Output Structure

### Video Clips
- **Location**: `output/highlight_clips/[video_name]/`
- **Naming**: `highlight_001_dunk_12.5s_to_15.2s.mp4`
- **Format**: MP4 with H.264 codec and AAC audio

### Metadata
- **Frame Metadata**: Timestamps and extraction info
- **Detection Results**: Player bounding boxes and confidence scores
- **Pose Data**: Keypoint coordinates and confidence values
- **Action Segments**: Grouped consecutive frames with same action
- **Clip Information**: Start/end times, durations, confidence scores

## 🔧 Customization

### Adding New Actions
1. Extend the `ActionClassifier` class in `action_classifier.py`
2. Add new classification methods following the existing pattern
3. Update the `classify_frame` method to include your new action
4. Modify the segment grouping logic if needed

### Improving Detection Accuracy
- **Detection**: Try different YOLO model sizes (nano → small → medium → large)
- **Pose**: Experiment with different pose estimation models
- **Classification**: Adjust height thresholds in `config.py`
- **Temporal**: Modify minimum/maximum action frame requirements

### Performance Optimization
- **Frame Sampling**: Increase `FRAME_SAMPLE_RATE` to process fewer frames
- **Model Size**: Use smaller YOLO models for faster detection
- **Batch Processing**: Process multiple videos in sequence

## 🧪 Testing and Validation

### Test Videos
- Use short clips (10-30 seconds) for initial testing
- Include clear examples of dunks and three-point shots
- Test with different camera angles and player positions

### Validation Metrics
- **Precision**: Percentage of detected actions that are correct
- **Recall**: Percentage of actual actions that are detected
- **Temporal Accuracy**: How well clip boundaries match action timing

### Debugging
- Check intermediate outputs in each module's directory
- Review detection and pose visualization images
- Examine action classification confidence scores
- Verify clip timestamps against original video

## 🔮 Future Enhancements

### Advanced Action Recognition
- Replace rule-based logic with CNN-LSTM or 3D-CNN models
- Train on sports action datasets for better accuracy
- Add more action types (layups, blocks, steals, etc.)

### Player Tracking
- Implement player identity tracking across frames
- Add jersey number OCR for player identification
- Track player movement patterns and statistics

### Real-time Processing
- Optimize for live broadcast analysis
- Implement streaming video processing
- Add real-time highlight generation

### Enhanced Context
- Court line detection for shot distance estimation
- Scoreboard OCR for game context
- Crowd reaction analysis for highlight validation

## 📝 License

This project is designed for educational and research purposes. Please ensure you have appropriate rights to any video content you process.

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Better action recognition models
- Additional action types
- Performance optimizations
- User interface improvements
- Documentation enhancements

## 📚 References

- **YOLOv8**: Ultralytics YOLO implementation
- **MoveNet**: Google's pose estimation model
- **MoviePy**: Python video editing library
- **OpenCV**: Computer vision library

---

**Note**: This pipeline is designed to be a robust baseline for basketball highlight detection. The modular architecture makes it easy to replace components with more advanced models as they become available. 