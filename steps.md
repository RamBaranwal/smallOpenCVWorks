# 01 - YOLO Project Setup Guide

## Project Structure

```text
YOLO_Project/
│
├── .venv/
├── yolov8n.pt
│
├── camera_detection.py
├── video_detection.py
├── video_detection_save.py
├── streamlit_app.py
│
├── 01_Setup_Guide.md
├── 02_Webcam_Detection.md
├── 03_Video_Detection.md
├── 04_Streamlit_Detection.md
│
└── sample.mp4
```

---

# Software Requirements

* Python 3.11 or later
* Visual Studio Code
* Python Extension
* Pylance Extension
* Jupyter Extension *(Optional)*

---

# Step 1: Create a New Project Folder

Create a new **empty folder**.

Example:

```text
YOLO_Project/
```

---

# Step 2: Open the Folder in VS Code

1. Open Visual Studio Code.
2. Select **File → Open Folder**.
3. Choose the `YOLO_Project` folder.

---

# Step 3: Create a Virtual Environment

Open the Command Palette:

```text
Ctrl + Shift + P
```

Select:

```text
Python: Create Environment
```

Choose:

```text
.venv
```

When prompted to install packages from **PyPI**, click:

```text
Skip
```

VS Code automatically creates:

```text
.venv/
```

---

# Step 4: Install VS Code Extensions

Install the following extensions:

* Python
* Pylance
* Jupyter *(Optional)*

Shortcut:

```text
Ctrl + Shift + X
```

---

# Step 5: Open Terminal

Shortcut:

```text
Ctrl + `
```

or

```text
Terminal → New Terminal
```

---

# Step 6: Install Required Packages

```bash
pip install ultralytics
```

```bash
pip install opencv-python
```

```bash
pip install streamlit
```

```bash
pip install streamlit-webrtc
```

```bash
pip install av
```

Or install everything together:

```bash
pip install ultralytics opencv-python streamlit streamlit-webrtc av
```

---

# Step 7: Download the YOLO Model

Download the pretrained model provided by your instructor.

Supported models:

```text
yolov8n.pt
```

or

```text
yolov10.pt
```

Place the model inside your project folder.

Example:

```text
YOLO_Project/
│
├── yolov8n.pt
```

---

# Step 8: Project Files

```text
camera_detection.py
```

Real-time object detection using the laptop webcam.

---

```text
video_detection.py
```

Detect objects from an existing video file.

---

```text
video_detection_save.py
```

Detect objects and save the processed video.

---

```text
streamlit_app.py
```

Real-time object detection using Streamlit in a web browser.

---

# Step 9: Run the Programs

## Webcam Detection

```bash
python camera_detection.py
```

---

## Video Detection

```bash
python video_detection.py
```

---

## Video Detection + Save Output

```bash
python video_detection_save.py
```

---

## Streamlit Web Application

```bash
streamlit run streamlit_app.py
```

The browser opens automatically at:

```text
http://localhost:8501
```

---

# Folder Structure

```text
YOLO_Project/
│
├── .venv/
├── yolov8n.pt
├── sample.mp4
│
├── camera_detection.py
├── video_detection.py
├── video_detection_save.py
├── streamlit_app.py
│
├── 01_Setup_Guide.md
├── 02_Webcam_Detection.md
├── 03_Video_Detection.md
├── 04_Streamlit_Detection.md
│
└── output.mp4
```

---

# Project Workflow

```text
Create Project Folder
        ↓
Open Folder in VS Code
        ↓
Create .venv Environment
        ↓
Install Extensions
        ↓
Install Required Packages
        ↓
Download YOLO Model
        ↓
Create Python Files
        ↓
Run Webcam / Video / Streamlit Application
```

---

# Required Packages Summary

| Package          | Purpose                                         |
| ---------------- | ----------------------------------------------- |
| ultralytics      | Loads and runs the YOLO model                   |
| opencv-python    | Image and video processing                      |
| streamlit        | Creates the web application                     |
| streamlit-webrtc | Streams webcam in the browser                   |
| av               | Converts video frames between WebRTC and OpenCV |

---

# Files in This Project

| File                      | Purpose                           |
| ------------------------- | --------------------------------- |
| `camera_detection.py`     | Webcam object detection           |
| `video_detection.py`      | Detect objects from a video       |
| `video_detection_save.py` | Detect and save output video      |
| `streamlit_app.py`        | Browser-based real-time detection |
| `yolov8n.pt`              | Pretrained YOLO model             |
| `sample.mp4`              | Input video file                  |
| `output.mp4`              | Saved output video                |
