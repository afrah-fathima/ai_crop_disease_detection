import json
from pathlib import Path

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

from src.gradcam import make_gradcam_heatmap, overlay_heatmap
from src.advisory import get_advice

ROOT = Path(__file__).parent
MODEL_PATH = ROOT / "models" / "crop_disease_model.keras"
CLASSES_PATH = ROOT / "models" / "class_names.json"
IMG_SIZE = (224, 224)
CONFIDENCE_THRESHOLD = 0.65

st.set_page_config(page_title="AI Crop Disease Advisor", page_icon="🌿", layout="wide")
st.title("🌿 AI Crop Disease Detection & Advisory System")
st.write(
    "Upload a clear leaf photo to get a model prediction, confidence score, "
    "Grad-CAM explanation, and general treatment guidance."
)

@st.cache_resource
def load_artifacts():
    if not MODEL_PATH.exists() or not CLASSES_PATH.exists():
        return None, None
    model = tf.keras.models.load_model(MODEL_PATH, safe_mode=False, compile=False)
    with open(CLASSES_PATH, "r", encoding="utf-8") as f:
        classes = json.load(f)
    return model, classes

model, class_names = load_artifacts()

if model is None:
    st.warning(
        "The trained model is not included in this starter ZIP. Train it first using "
        "`python train.py --data_dir PlantVillage`, then restart Streamlit. "
        "See README.md for Google Colab instructions."
    )
    st.stop()

language = st.selectbox("Advisory language", ["English", "Hindi", "Malayalam", "Urdu"])
uploaded = st.file_uploader("Upload a leaf image", type=["jpg", "jpeg", "png"])

if uploaded:
    try:
        image = Image.open(uploaded).convert("RGB")
        st.image(image, caption="Uploaded leaf image", width=420)

        resized = image.resize(IMG_SIZE)
        arr = np.asarray(resized, dtype=np.float32)
        batch = np.expand_dims(arr, axis=0)
        # MobileNetV2 expects pixel values scaled to [-1, 1].
        batch = tf.keras.applications.mobilenet_v2.preprocess_input(batch)

        probabilities = model.predict(batch, verbose=0)[0]
        best_idx = int(np.argmax(probabilities))
        confidence = float(probabilities[best_idx])
        label = class_names[best_idx]

        left, right = st.columns(2)
        with left:
            st.subheader("Prediction")
            st.metric("Confidence", f"{confidence * 100:.1f}%")
            st.write(f"**Predicted class:** `{label.replace('___', ' — ').replace('_', ' ')}`")
            st.progress(min(max(confidence, 0.0), 1.0))

        with right:
            st.subheader("Top predictions")
            top_indices = np.argsort(probabilities)[::-1][:3]
            for idx in top_indices:
                st.write(f"{class_names[int(idx)].replace('___', ' — ')}: **{probabilities[idx]*100:.1f}%**")

        if confidence < CONFIDENCE_THRESHOLD:
            st.error(
                "The model is not confident enough to make a reliable prediction. "
                "Please upload a sharper, well-lit photo showing one leaf clearly. "
                "Avoid guessing from this result."
            )
        else:
            st.success("The model produced a prediction above the confidence threshold.")
            st.subheader("Treatment and prevention guidance")
            advice = get_advice(label, language)
            st.write(advice)

        st.subheader("What influenced the prediction? (Grad-CAM)")
        try:
            heatmap = make_gradcam_heatmap(batch, model)
            visual = overlay_heatmap(np.asarray(resized), heatmap)
            st.image(visual, caption="Grad-CAM: warmer regions indicate areas that influenced the model", width=520)
        except Exception as exc:
            st.info(f"Grad-CAM could not be generated for this model: {exc}")

        st.caption(
            "Important: This is an educational decision-support prototype, not a substitute "
            "for advice from an agricultural extension officer. Confirm serious cases locally "
            "before applying pesticides or other treatments."
        )
    except Exception as exc:
        st.error(f"Could not process this image. Please try a JPG or PNG leaf photo. Details: {exc}")
