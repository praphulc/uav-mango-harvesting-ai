# AI-Powered Autonomous UAV Framework for Mango Harvesting

An AI-driven computer vision and autonomous navigation framework developed during the **Summer Internship Program (SIP 2025)** at the **Department of Mechanical Engineering, NIT Calicut** (guided by Dr. Gangadhara Kiran Kumar L, in collaboration with Mahadev Manoj).

![YOLOv8 Mango Detection](assets/detection.png)

## Overview
This project combines real-time deep learning perception with a modular autonomous UAV navigation architecture designed for precision mango harvesting, fruit quality assessment, and collision-free orchard flight.

## Key Features
- **Custom 4-Class YOLOv8n Detector:** Trained on **1,400+ images** (~400 captured at NIT Calicut campus + 1,000+ public images) annotated via LabelImg and Roboflow to detect `Mango`, `Mango Tree`, `Stem`, and `Rot`.
- **Real-Time Perception & Edge Benchmarking:** Trained for 64 epochs (640×640, batch size 8, CUDA GPU), achieving **~11.3 ms inference latency** on live OpenCV webcam feeds, alongside deployment benchmarking across PyTorch (`.pt`) and TensorFlow Lite formats.
- **Hybrid Path Planning & Multi-Sensor Fusion:** Modular autonomy framework integrating **A\*** and **RRT\*** path planning with TF03 LiDAR, GPS, IMU, HRS04C Ultrasonic sensors, and RGB camera input.
- **Interactive 3D UAV Simulation:** GPU-accelerated **Streamlit** dashboard for configuring obstacle density, LiDAR range/resolution, and drone speed while visualizing 3D trajectories in real time.

![Streamlit 3D UAV Simulation](assets/streamlit_sim.png)

## System Architecture
![Autonomous UAV Workflow](assets/workflow.png)

## Repository Structure
```text
uav-mango-harvesting-ai/
├── assets/                   # Detection, workflow, and simulation screenshots
├── detection/
│   └── skeletonforyolo.py    # YOLOv8n training, validation, and inference script
├── framework/
│   └── uav_config.py         # Modular sensor configuration and mission logic
└── requirements.txt          # Python dependencies
```
## Tech Stack
- **Deep Learning & Computer Vision:** Python, PyTorch, Ultralytics YOLOv8, OpenCV
- **Dataset & Annotation:** LabelImg, Roboflow
- **Simulation & Visualization:** Streamlit, MATLAB, NumPy, Matplotlib

## Quickstart
```bash
git clone https://github.com/praphulc/uav-mango-harvesting-ai.git
cd uav-mango-harvesting-ai
pip install -r requirements.txt
```

Train and evaluate the YOLOv8n model (ensure your dataset and `source.yaml` are in the working directory):
```bash
python detection/skeletonforyolo.py
```

