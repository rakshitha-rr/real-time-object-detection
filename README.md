# Real-Time Object Detection and Classification System

A modular Streamlit web application for real-time object detection and multi-label image classification on the **PASCAL VOC 2007** dataset (20 object categories), combining **YOLOv8n** for object localization and **MobileNetV2** with optimized per-class thresholds for image classification.

---

## Features

1. **Image Upload and Detection**
   - Upload `JPG`, `JPEG`, or `PNG` images.
   - Side-by-side original and annotated output view.
   - YOLOv8n bounding boxes, class labels, and confidence scores.
   - MobileNetV2 classification probabilities evaluated against `optimized_thresholds_C.npy`.
   - Graceful handling when no objects are detected.

2. **Live Webcam Detection**
   - Start and stop live camera capture directly from the dashboard.
   - Real-time YOLOv8n bounding boxes, labels, confidence scores, and live FPS readout.
   - Proper camera resource cleanup (`cv2.VideoCapture.release()`) and permission/device error handling.

3. **Video Upload and Detection**
   - Upload `MP4`, `AVI`, or `MOV` videos.
   - Memory-efficient frame-by-frame OpenCV processing with Start, Pause/Resume, and Stop controls.
   - Preserves original video resolution and FPS.
   - Interactive playback and one-click MP4 download of the processed video.

---

## Technologies Used

- **Frontend / Dashboard:** Streamlit
- **Object Detection:** Ultralytics YOLOv8n
- **Image Classification:** TensorFlow / Keras (MobileNetV2)
- **Computer Vision & Video I/O:** OpenCV, Pillow
- **Data & Numerics:** NumPy, Pandas

---

## Project Structure

```text
Real_Time_Object_Detection/
├── app.py                              # Main Streamlit dashboard
├── prediction_pipeline.py              # Team prediction pipeline (place in root)
├── requirements.txt                    # Python dependencies
├── README.md                           # Project documentation
├── models/
│   ├── mobilenetv2_finetuned.keras     # Fine-tuned MobileNetV2 classifier
│   ├── yolov8n_voc2007.pt              # Trained YOLOv8n detector
│   └── optimized_thresholds_C.npy      # Optimized per-class thresholds
├── modules/
│   ├── __init__.py
│   ├── model_loader.py                 # Safe artifact checks & model loaders
│   ├── image_processing.py             # Image decoding, YOLO & MobileNetV2 inference
│   ├── webcam.py                       # Live webcam capture & cleanup
│   └── video_processing.py             # Frame-by-frame video processing & export
├── assets/                             # Optional static assets / sample inputs
└── outputs/                            # Processed output videos
```

---

## Installation & Setup

### 1. Place Required Model & Pipeline Files

Before running full inference, place your team's deliverables from `Member5_Final_Deliverables` into the workspace:

- `prediction_pipeline.py` → project root (`Real_Time_Object_Detection/prediction_pipeline.py`)
- `mobilenetv2_finetuned.keras` → `models/mobilenetv2_finetuned.keras`
- `yolov8n_voc2007.pt` → `models/yolov8n_voc2007.pt`
- `optimized_thresholds_C.npy` → `models/optimized_thresholds_C.npy`

### 2. Create a Python Environment & Install Dependencies

Using `uv` (recommended, Python 3.11 or 3.12 for TensorFlow compatibility):

```powershell
uv venv --python 3.11 .venv
.\.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
```

Or using standard `pip`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Run the Application

```powershell
streamlit run app.py
```

---

## How to Use

1. **Sidebar Controls:** Switch between **Image Detection**, **Live Webcam**, and **Video Detection**, adjust YOLO Confidence / IoU thresholds, or change the webcam device index.
2. **System Status Panel:** Verify that all 4 model/pipeline artifacts show ✅ in the sidebar. If you add files while the app is running, click **Reload Models**.
3. **Image Detection:** Upload an image to inspect bounding boxes, detection confidence table, and MobileNetV2 classification results.
4. **Live Webcam:** Click **Start Webcam** to begin real-time detection and **Stop Webcam** to release the camera.
5. **Video Detection:** Upload a video, click **Start Processing** (use **Pause/Resume** or **Stop** as needed), preview the result, and click **Download Processed Video**.

---

## Model Information & Evaluation Results

- **Dataset:** PASCAL VOC 2007 (20 object classes: `aeroplane`, `bicycle`, `bird`, `boat`, `bottle`, `bus`, `car`, `cat`, `chair`, `cow`, `diningtable`, `dog`, `horse`, `motorbike`, `person`, `pottedplant`, `sheep`, `sofa`, `train`, `tvmonitor`).
- **Detector:** YOLOv8n (`yolov8n_voc2007.pt`) — default confidence threshold `0.25`, NMS IoU threshold `0.35`
  - Test Images: `4,952` | Instances: `14,976`
  - Precision: `73.77%` | Recall: `63.44%`
  - mAP@50: `70.50%` | mAP@50-95: `48.41%`
  - Inference Speed: `2.8 ms/image` (Tesla T4)
- **Classifier:** Fine-tuned MobileNetV2 (`mobilenetv2_finetuned.keras`, `224 × 224 RGB`) with validation-optimized per-class thresholds (`optimized_thresholds_C.npy`)
  - Exact Match Accuracy: `31.04%` | Hamming Loss: `5.94%`
  - Micro Precision: `60.94%` | Micro Recall: `63.68%`
  - Micro F1: `62.28%` | Macro F1: `58.55%`

---

## Known Limitations

- **Model files required for inference:** Without the trained weights in `models/`, the UI runs in status/standby mode and reports missing artifacts rather than generating fake predictions.
- **Pipeline verification:** Once `prediction_pipeline.py` is placed in the root directory, verify its function signatures and preprocessing conventions against `modules/image_processing.py` if custom preprocessing is used.
- **Browser-based webcam:** `cv2.VideoCapture` accesses the camera attached to the host machine running Streamlit (local execution).
- **Video codec availability:** MP4 encoding uses `mp4v` (with `avc1` / `XVID` fallback) depending on the OpenCV build and OS codecs installed.
