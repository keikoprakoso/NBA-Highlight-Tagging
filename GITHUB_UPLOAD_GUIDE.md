# 🚀 GitHub Upload Guide

This guide will walk you through uploading your Basketball Highlight Detection Pipeline to GitHub.

## 📋 Prerequisites

1. **GitHub Account**: Create one at [github.com](https://github.com)
2. **Git**: Install Git on your system
3. **GitHub CLI** (optional): For easier GitHub interactions

## 🔧 Step-by-Step Upload Process

### Step 1: Initialize Git Repository

```bash
# Navigate to your project directory
cd "NBA Highlight Tagging"

# Initialize Git repository
git init

# Add all files to Git
git add .

# Make initial commit
git commit -m "Initial commit: Basketball Highlight Detection Pipeline"
```

### Step 2: Create GitHub Repository

#### Option A: Using GitHub Website
1. Go to [github.com](https://github.com)
2. Click the "+" icon in the top right
3. Select "New repository"
4. Fill in the details:
   - **Repository name**: `basketball-highlight-detection`
   - **Description**: `Advanced computer vision pipeline for automatic basketball highlight detection`
   - **Visibility**: Public (recommended) or Private
   - **Initialize with**: Don't initialize (we already have files)
5. Click "Create repository"

#### Option B: Using GitHub CLI
```bash
# Install GitHub CLI if you haven't already
# macOS: brew install gh
# Windows: winget install GitHub.cli
# Linux: See https://github.com/cli/cli#installation

# Login to GitHub
gh auth login

# Create repository
gh repo create basketball-highlight-detection \
  --description "Advanced computer vision pipeline for automatic basketball highlight detection" \
  --public \
  --source=. \
  --remote=origin \
  --push
```

### Step 3: Connect Local Repository to GitHub

```bash
# Add remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/basketball-highlight-detection.git

# Set main branch (GitHub now uses 'main' by default)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 4: Verify Upload

1. Go to your repository URL: `https://github.com/YOUR_USERNAME/basketball-highlight-detection`
2. Verify all files are uploaded correctly
3. Check that the README.md displays properly

## 📁 Files That Will Be Uploaded

### ✅ Included Files
- `src/` - Main pipeline source code
- `tests/` - Test scripts
- `examples/` - Example scripts
- `docs/` - Documentation
- `requirements.txt` - Python dependencies
- `config.py` - Configuration
- `run_pipeline.py` - Main runner
- `working_pipeline.py` - Working demo
- `README.md` - Project documentation
- `LICENSE` - MIT License
- `CONTRIBUTING.md` - Contributing guidelines
- `setup.py` - Package setup
- `pyproject.toml` - Modern Python packaging
- `.github/` - GitHub templates and workflows

### ❌ Excluded Files (via .gitignore)
- `input_videos/` - Large video files
- `output/` - Generated outputs
- `yolov8n.pt` - Large model file
- `__pycache__/` - Python cache
- `.venv/` - Virtual environment
- `.DS_Store` - macOS system files

## 🎯 Repository Features

### GitHub Templates
- **Issue Templates**: Bug reports and feature requests
- **Pull Request Template**: Standardized PR format
- **Contributing Guidelines**: Clear contribution process

### GitHub Actions
- **CI/CD Pipeline**: Automated testing and building
- **Code Quality**: Linting, formatting, and type checking
- **Test Coverage**: Automated test coverage reporting

### Documentation
- **README.md**: Comprehensive project overview
- **API Documentation**: Code documentation
- **Usage Examples**: Practical examples

## 🔄 Updating Your Repository

### Regular Updates
```bash
# Make your changes
# Add files
git add .

# Commit changes
git commit -m "Description of your changes"

# Push to GitHub
git push origin main
```

### Adding New Features
```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes
# Test your changes

# Commit and push
git add .
git commit -m "Add: new feature description"
git push origin feature/new-feature

# Create Pull Request on GitHub
```

## 📊 Repository Statistics

After uploading, your repository will show:
- **Stars**: Community interest
- **Forks**: Community contributions
- **Issues**: Bug reports and feature requests
- **Pull Requests**: Community contributions
- **Actions**: CI/CD status

## 🎉 Post-Upload Checklist

- [ ] Repository is public and accessible
- [ ] README.md displays correctly
- [ ] All source code is uploaded
- [ ] License is visible
- [ ] Contributing guidelines are clear
- [ ] Issue templates work
- [ ] GitHub Actions are running
- [ ] Repository description is complete
- [ ] Topics/tags are added (basketball, computer-vision, etc.)

## 🔗 Sharing Your Repository

### Repository URL
```
https://github.com/YOUR_USERNAME/basketball-highlight-detection
```

### Clone URL
```bash
git clone https://github.com/YOUR_USERNAME/basketball-highlight-detection.git
```

### Installation
```bash
pip install git+https://github.com/YOUR_USERNAME/basketball-highlight-detection.git
```

## 🚀 Next Steps

1. **Add Topics**: Go to repository settings and add relevant topics
2. **Create Releases**: Tag important versions
3. **Enable Discussions**: For community engagement
4. **Set up Wiki**: For detailed documentation
5. **Add Security Policy**: For vulnerability reporting

## 📞 Support

If you encounter issues:
1. Check GitHub's documentation
2. Search for similar issues on GitHub
3. Ask in GitHub Discussions
4. Create an issue in your repository

---

**Your Basketball Highlight Detection Pipeline is now ready for the world!** 🏀✨ 