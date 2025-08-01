# Contributing to Basketball Highlight Detection Pipeline

Thank you for your interest in contributing to the Basketball Highlight Detection Pipeline! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### 1. Fork the Repository
1. Go to the main repository page
2. Click the "Fork" button in the top right
3. Clone your forked repository locally

### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Your Changes
- Follow the coding standards below
- Add tests for new functionality
- Update documentation as needed

### 4. Commit Your Changes
```bash
git add .
git commit -m "Add: brief description of your changes"
```

### 5. Push and Create a Pull Request
```bash
git push origin feature/your-feature-name
```

## 📋 Coding Standards

### Python Code Style
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and concise

### Example:
```python
def extract_frames_from_video(video_path: str, sample_rate: int = 30) -> dict:
    """
    Extract frames from video file at specified sample rate.
    
    Args:
        video_path (str): Path to input video file
        sample_rate (int): Extract every Nth frame
        
    Returns:
        dict: Metadata about extracted frames
    """
    # Implementation here
    pass
```

### File Organization
- Keep related functionality in the same module
- Use clear, descriptive file names
- Follow the existing project structure

## 🧪 Testing

### Running Tests
```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_video_processor.py

# Run with coverage
python -m pytest --cov=src tests/
```

### Writing Tests
- Create test files in the `tests/` directory
- Use descriptive test names
- Test both success and error cases
- Mock external dependencies when appropriate

### Example Test:
```python
def test_extract_frames_from_video():
    """Test frame extraction from video file."""
    # Arrange
    video_path = "tests/test_data/sample_video.mp4"
    
    # Act
    result = extract_frames_from_video(video_path)
    
    # Assert
    assert result["total_frames"] > 0
    assert "frame_paths" in result
```

## 📚 Documentation

### Code Documentation
- Add docstrings to all public functions and classes
- Include type hints for function parameters and return values
- Document complex algorithms and business logic

### README Updates
- Update README.md for new features
- Add usage examples
- Update installation instructions if needed

## 🐛 Bug Reports

### Before Submitting a Bug Report
1. Check existing issues to avoid duplicates
2. Try to reproduce the issue with the latest version
3. Check the documentation for solutions

### Bug Report Template
```
**Bug Description:**
Brief description of the issue

**Steps to Reproduce:**
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior:**
What should happen

**Actual Behavior:**
What actually happens

**Environment:**
- OS: [e.g., macOS 12.0]
- Python Version: [e.g., 3.9.7]
- Package Versions: [from requirements.txt]

**Additional Information:**
Screenshots, error logs, etc.
```

## ✨ Feature Requests

### Feature Request Template
```
**Feature Description:**
Brief description of the requested feature

**Use Case:**
Why this feature would be useful

**Proposed Implementation:**
Optional: How you think this could be implemented

**Additional Information:**
Any other relevant details
```

## 🔧 Development Setup

### Prerequisites
- Python 3.8+
- Git
- Virtual environment tool (venv, conda, etc.)

### Setup Steps
```bash
# Clone your fork
git clone https://github.com/yourusername/basketball-highlight-detection.git
cd basketball-highlight-detection

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest pytest-cov black flake8

# Run tests to verify setup
python -m pytest tests/
```

## 📝 Pull Request Guidelines

### Before Submitting
- [ ] Code follows style guidelines
- [ ] Tests pass locally
- [ ] Documentation is updated
- [ ] No large files are committed (use .gitignore)

### Pull Request Template
```
**Description:**
Brief description of changes

**Type of Change:**
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Refactoring

**Testing:**
- [ ] Added tests for new functionality
- [ ] All tests pass
- [ ] Manual testing completed

**Screenshots:**
If applicable, add screenshots

**Additional Notes:**
Any additional information
```

## 🏷️ Issue Labels

We use the following labels to categorize issues:
- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Improvements or additions to documentation
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention is needed
- `question`: Further information is requested

## 📞 Getting Help

If you need help with contributing:
1. Check the documentation in the `docs/` directory
2. Search existing issues and discussions
3. Create a new issue with the "question" label
4. Join our community discussions

## 🎉 Recognition

Contributors will be recognized in:
- The project README
- Release notes
- GitHub contributors page

Thank you for contributing to the Basketball Highlight Detection Pipeline! 🏀 