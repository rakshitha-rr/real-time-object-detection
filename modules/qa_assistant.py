"""Built-in factual Q&A knowledge base for AuraLens (no external API key required)."""

from __future__ import annotations

from dataclasses import dataclass

from modules.model_loader import VOC_CLASSES


@dataclass(frozen=True)
class QAEntry:
    keywords: tuple[str, ...]
    title: str
    answer: str


_KNOWLEDGE_BASE: list[QAEntry] = [
    QAEntry(
        keywords=("yolo", "yolov8", "yolov8n", "detector", "detection", "bounding box", "map", "iou"),
        title="YOLOv8n Object Detector",
        answer=(
            "**YOLOv8n** (You Only Look Once v8 Nano) is our real-time object detection model "
            "(`models/yolov8n_voc2007.pt`), fine-tuned on **PASCAL VOC 2007**.\n\n"
            "- **Role:** Localizes objects with bounding boxes, class labels, and confidence scores.\n"
            "- **Settings:** Default Confidence Threshold = `0.25`, NMS IoU Threshold = `0.35`.\n"
            "- **Test Performance (4,952 images / 14,976 instances):**\n"
            "  - **Precision:** `73.77%` | **Recall:** `63.44%`\n"
            "  - **mAP@50:** `70.50%` | **mAP@50-95:** `48.41%`\n"
            "  - **Inference Speed:** `2.8 ms/image` (Tesla T4)"
        ),
    ),
    QAEntry(
        keywords=("mobilenet", "mobilenetv2", "classifier", "classification", "keras", "f1", "hamming"),
        title="MobileNetV2 Multi-Label Classifier",
        answer=(
            "**MobileNetV2** (`models/mobilenetv2_finetuned.keras`) is a lightweight convolutional neural network "
            "fine-tuned with **Weighted Binary Cross-Entropy** for multi-label image classification.\n\n"
            "- **Input Format:** `224 × 224` RGB image, normalized to `[0.0, 1.0]` (`/ 255.0`).\n"
            "- **Output:** Probabilities across all **20 PASCAL VOC 2007** categories.\n"
            "- **Test Performance:**\n"
            "  - **Micro F1:** `62.28%` | **Macro F1:** `58.55%`\n"
            "  - **Micro Precision:** `60.94%` | **Micro Recall:** `63.68%`\n"
            "  - **Exact Match Accuracy:** `31.04%` | **Hamming Loss:** `5.94%`"
        ),
    ),
    QAEntry(
        keywords=("threshold", "thresholds", "optimized", "npy", "cutoff", "optimized_thresholds"),
        title="Optimized Per-Class Thresholds",
        answer=(
            "`models/optimized_thresholds_C.npy` stores **20 validation-tuned probability thresholds** "
            "(one per PASCAL VOC 2007 class) instead of using a single `0.50` cutoff for every class. "
            "A class is marked **Applicable (✅)** when its MobileNetV2 probability meets or exceeds its "
            "class-specific threshold."
        ),
    ),
    QAEntry(
        keywords=("dataset", "voc", "pascal", "classes", "categories", "20", "tomato", "wrong", "out of domain"),
        title="PASCAL VOC 2007 Dataset & 20 Classes",
        answer=(
            "Both models were trained on **PASCAL VOC 2007**, which contains **20 object categories**:\n\n"
            f"`{', '.join(VOC_CLASSES)}`\n\n"
            "**Why unsupported objects (like a tomato) can show a wrong label:** Closed-set classifiers only "
            "know these 20 classes and have no `'unknown'` output. AuraLens includes a **Cross-Model Consistency "
            "Check** that warns you when YOLOv8n detects 0 VOC objects."
        ),
    ),
    QAEntry(
        keywords=("stack", "tech", "technology", "libraries", "streamlit", "opencv", "tensorflow", "ultralytics", "python"),
        title="Technology Stack & Architecture",
        answer=(
            "AuraLens is built with a modular Python architecture:\n\n"
            "- **Frontend:** Streamlit (`app.py`, `modules/ui_components.py`)\n"
            "- **Object Detection:** Ultralytics YOLOv8n (`yolov8n_voc2007.pt`)\n"
            "- **Classification:** TensorFlow / Keras (`mobilenetv2_finetuned.keras`)\n"
            "- **Image & Video I/O:** OpenCV (`cv2`), Pillow (`PIL`), NumPy, Pandas\n"
            "- **Pipeline Integration:** `prediction_pipeline.py` & `modules/model_loader.py`"
        ),
    ),
    QAEntry(
        keywords=("webcam", "camera", "live", "browser", "webrtc"),
        title="Live Camera Mode",
        answer=(
            "**Live Camera** supports two modes:\n\n"
            "- **Browser Camera (Cloud & Mobile):** Uses `st.camera_input` so your browser or phone camera "
            "works directly on Streamlit Community Cloud.\n"
            "- **Local OpenCV Stream:** Uses `cv2.VideoCapture` for continuous real-time FPS detection when "
            "running locally, with automatic `cap.release()` cleanup."
        ),
    ),
    QAEntry(
        keywords=("video", "mp4", "avi", "mov", "download", "export", "pause", "stop"),
        title="Video Processing & Export",
        answer=(
            "**Video Processing** accepts **MP4, AVI, and MOV** files and processes them frame-by-frame with "
            "OpenCV (`modules/video_processing.py`) to keep memory usage low. You can **Start**, **Pause/Resume**, "
            "or **Stop** processing, view object frequency charts, and download the annotated MP4."
        ),
    ),
    QAEntry(
        keywords=("mochi", "character", "mascot", "celebrate", "login", "google", "oauth"),
        title="AuraLens UI, Mochi & Sign-In",
        answer=(
            "- **Mochi:** Our roaming pastel sprite that greets signed-in users by name and triggers a "
            "celebration shower (`st.balloons()` + `st.snow()`) when clicked.\n"
            "- **Sign-In:** Supports **Google / Microsoft OAuth** (via Streamlit native `st.login` when "
            "configured in Secrets) as well as **Email & Password** sign-in."
        ),
    ),
]


QUICK_QUESTIONS: list[str] = [
    "What is YOLOv8n?",
    "How does MobileNetV2 work?",
    "What are the 20 supported classes?",
    "What are the model accuracy metrics?",
    "What technology stack is used?",
    "How does video processing work?",
]


def answer_project_question(question: str) -> str:
    """Return a clear, factual answer about any component used in AuraLens."""
    q = question.strip().lower()
    if not q:
        return "Ask me anything about YOLOv8n, MobileNetV2, the 20 VOC classes, metrics, or how AuraLens works!"

    best_entry: QAEntry | None = None
    best_score = 0
    for entry in _KNOWLEDGE_BASE:
        score = sum(1 for kw in entry.keywords if kw in q)
        if score > best_score:
            best_score = score
            best_entry = entry

    if best_entry is not None and best_score > 0:
        return f"### {best_entry.title}\n\n{best_entry.answer}"

    return (
        "I can answer questions about **YOLOv8n**, **MobileNetV2**, **optimized thresholds**, "
        "**PASCAL VOC 2007 (20 classes)**, **evaluation metrics**, **Image/Webcam/Video modes**, "
        "and the **tech stack**. Try clicking one of the quick questions above!"
    )
