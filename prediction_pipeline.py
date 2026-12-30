
import os
import numpy as np
import tensorflow as tf
from PIL import Image
from ultralytics import YOLO

# Automatically locate files in this module's folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CLASSIFICATION_MODEL_PATH = os.path.join(
    BASE_DIR, "mobilenetv2_finetuned.keras"
)

THRESHOLD_PATH = os.path.join(
    BASE_DIR, "optimized_thresholds_C.npy"
)

DETECTION_MODEL_PATH = os.path.join(
    BASE_DIR, "yolov8n_voc2007.pt"
)

CLASS_NAMES = [
    "aeroplane", "bicycle", "bird", "boat", "bottle",
    "bus", "car", "cat", "chair", "cow",
    "diningtable", "dog", "horse", "motorbike", "person",
    "pottedplant", "sheep", "sofa", "train", "tvmonitor"
]

CONFIDENCE_THRESHOLD = 0.25
NMS_IOU_THRESHOLD = 0.35


def load_prediction_models():

    for path in [
        CLASSIFICATION_MODEL_PATH,
        THRESHOLD_PATH,
        DETECTION_MODEL_PATH
    ]:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Required model file missing: {path}")

    classification_model = tf.keras.models.load_model(
        CLASSIFICATION_MODEL_PATH,
        compile=False
    )

    thresholds = np.load(THRESHOLD_PATH)

    detection_model = YOLO(DETECTION_MODEL_PATH)

    return classification_model, thresholds, detection_model


def predict_classification(image_path, classification_model, thresholds):

    image = Image.open(image_path).convert("RGB")
    image = image.resize((224, 224))

    image_array = np.asarray(image, dtype=np.float32) / 255.0
    image_array = np.expand_dims(image_array, axis=0)

    probabilities = classification_model.predict(
        image_array, verbose=0
    )[0]

    predictions = []

    for i, class_name in enumerate(CLASS_NAMES):

        if probabilities[i] >= thresholds[i]:

            predictions.append({
                "class": class_name,
                "confidence": float(probabilities[i])
            })

    predictions.sort(
        key=lambda x: x["confidence"],
        reverse=True
    )

    return predictions


def predict_detection(image_path, detection_model):

    results = detection_model.predict(
        source=image_path,
        conf=CONFIDENCE_THRESHOLD,
        iou=NMS_IOU_THRESHOLD,
        verbose=False
    )

    detections = []

    for box in results[0].boxes:

        class_id = int(box.cls[0])

        detections.append({
            "class": detection_model.names[class_id],
            "confidence": float(box.conf[0]),
            "bounding_box": box.xyxy[0].tolist()
        })

    return detections


def predict_both(
    image_path,
    classification_model,
    thresholds,
    detection_model
):

    return {
        "classification": predict_classification(
            image_path, classification_model, thresholds
        ),
        "detection": predict_detection(
            image_path, detection_model
        )
    }
