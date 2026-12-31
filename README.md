# AuraLens ✳ Studio — Real-Time Object Detection & Classification

A full-stack computer vision web application built with **Streamlit**, **YOLOv8n**, **MobileNetV2**, and **OpenCV** on the **PASCAL VOC 2007** benchmark (20 object categories).

🔗 **Live App:** [https://real-time-object-detection-7nh7dzwetkkx8yrrg4fsyq.streamlit.app](https://real-time-object-detection-7nh7dzwetkkx8yrrg4fsyq.streamlit.app)

---

## ✨ Key Features

- **🔐 Authentication Gate:**
  - 1-click **Google OAuth** login (via Streamlit native `st.login` + `Authlib`) when configured in Streamlit Secrets, plus **Email & Password** sign-in.
- **🖼️ Image Analysis:**
  - Upload `JPG`, `JPEG`, or `PNG` images for dual-model inference.
  - **YOLOv8n** bounding-box localization with confidence scores and downloadable annotated PNG output.
  - **MobileNetV2** multi-label classification evaluated against 20 validation-optimized per-class thresholds (`optimized_thresholds_C.npy`).
  - **Applicable Classification Spotlight** & **Cross-Model Consistency Check** (alerts when an image is outside the 20 VOC classes).
  - Interactive **Probability Chart** vs. per-class thresholds.
- **📹 Live Camera:**
  - **Browser Camera (Cloud & Mobile)** via `st.camera_input` for deployed web usage.
  - **Local OpenCV Stream** via `cv2.VideoCapture` with live FPS readout and automatic camera resource cleanup.
- **🎬 Video Processing:**
  - Upload `MP4`, `AVI`, or `MOV` clips for memory-efficient frame-by-frame YOLOv8n detection.
  - **Start**, **Pause/Resume**, and **Stop** controls, object frequency chart, in-app playback, and **MP4 download**.
- **💬 Ask AuraLens (Project Q&A Assistant):**
  - Built-in interactive Q&A tab answering questions about YOLOv8n, MobileNetV2, metrics, thresholds, and the 20 VOC categories.
- **🎨 Soft Blush-Cream Editorial UI:**
  - Custom `Instrument Serif` + `Plus Jakarta Sans` typography, sidebar category explorer, and a roaming **Starburst Lens** symbol that greets signed-in users and triggers a celebration shower on click.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | Streamlit, Custom HTML/CSS/SVG |
| **Object Detection** | Ultralytics YOLOv8n (`yolov8n_voc2007.pt`) |
| **Image Classification** | TensorFlow / Keras MobileNetV2 (`mobilenetv2_finetuned.keras`) |
| **Vision & Video I/O** | OpenCV (`cv2`), Pillow (`PIL`) |
| **Data & Numerics** | NumPy, Pandas |
| **Authentication** | Streamlit `st.login` (`Authlib`), Session Auth |
| **Testing** | Pytest, Streamlit `AppTest` |

---

## 📊 Model Performance (PASCAL VOC 2007)

### YOLOv8n Object Detector (`conf=0.25`, `iou=0.35`)
- **Test Split:** 4,952 images / 14,976 instances
- **Precision:** `73.77%` | **Recall:** `63.44%`
- **mAP@50:** `70.50%` | **mAP@50-95:** `48.41%`
- **Inference Speed:** `2.8 ms/image` (Tesla T4)

### MobileNetV2 Classifier (`224 × 224 RGB`, `[0, 1]` normalization)
- **Exact Match Accuracy:** `31.04%` | **Hamming Loss:** `5.94%`
- **Micro Precision:** `60.94%` | **Micro Recall:** `63.68%`
- **Micro F1:** `62.28%` | **Macro F1:** `58.55%`

### Supported 20 Categories
- **Vehicles:** `aeroplane`, `bicycle`, `boat`, `bus`, `car`, `motorbike`, `train`
- **Animals:** `bird`, `cat`, `cow`, `dog`, `horse`, `sheep`
- **Indoor & Objects:** `bottle`, `chair`, `diningtable`, `pottedplant`, `sofa`, `tvmonitor`
- **People:** `person`

---

## 📁 Project Structure

```text
Real_Time_Object_Detection/
├── app.py                              # Main Streamlit application
├── prediction_pipeline.py              # Team prediction pipeline reference
├── requirements.txt                    # Python dependencies
├── packages.txt                        # System apt packages for Streamlit Cloud (libgl1, libglib2.0-0)
├── README.md                           # Project documentation
├── .streamlit/
│   └── config.toml                     # Soft blush-cream theme & server config
├── models/
│   ├── mobilenetv2_finetuned.keras     # Fine-tuned MobileNetV2 classifier
│   ├── yolov8n_voc2007.pt              # Trained YOLOv8n detector
│   └── optimized_thresholds_C.npy      # 20 validation-optimized thresholds
├── modules/
│   ├── __init__.py
│   ├── model_loader.py                 # Safe artifact checks & model loaders
│   ├── image_processing.py             # Image decoding, YOLO & MobileNetV2 inference
│   ├── webcam.py                       # Local OpenCV webcam capture & cleanup
│   ├── video_processing.py             # Frame-by-frame video processing & MP4 export
│   ├── ui_components.py                # Editorial hero, roaming symbol, and empty states
│   └── qa_assistant.py                 # Built-in Ask AuraLens Q&A knowledge base
├── tests/
│   └── test_app_modules.py             # Unit tests for core modules
└── outputs/                            # Generated output videos (gitignored)
```

---

## 🚀 Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/rakshitha-rr/real-time-object-detection.git
cd real-time-object-detection
```

### 2. Create a Virtual Environment & Install Dependencies
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Launch the App
```powershell
streamlit run app.py
```

---

## ☁️ Deploying on Streamlit Community Cloud

1. Push the repository to GitHub (`main` branch, main file `app.py`, Python **3.11**).
2. *(Optional for 1-click Google OAuth)* Add `[auth]` and `[auth.google]` credentials in **App Settings → Secrets**:
   ```toml
   [auth]
   redirect_uri = "https://<your-app>.streamlit.app/oauth2callback"
   cookie_secret = "<random-secret-key>"

   [auth.google]
   client_id = "<google-client-id>"
   client_secret = "<google-client-secret>"
   server_metadata_url = "https://accounts.google.com/.well-known/openid-configuration"
   ```

---

## 🧪 Running Tests

```powershell
pytest -v
```

---

## ⚠️ Known Limitations

- **Closed-Set Vocabulary:** Both models only recognize the 20 PASCAL VOC 2007 classes; unsupported objects (e.g., food/fruits) trigger an out-of-domain warning when YOLOv8n detects zero VOC objects.
- **Cloud Webcam:** `cv2.VideoCapture(0)` requires local execution; on Streamlit Cloud, use **Browser Camera (Cloud & Mobile)**.
