import streamlit as st
import tensorflow as tf
import numpy as np
import pandas as pd
from PIL import Image, ImageOps

MODEL_PATH = "Rice_Leaf_Disease_Model.keras"
CLASS_NAMES = [
    "Bacterial Leaf Blight",
    "Brown Spot",
    "Leaf Smut"
]

st.set_page_config(
    page_title="Rice Leaf Disease Detection",
    page_icon="🌾",
    layout="wide"
)

@st.cache_resource
def load_trained_model():
    return tf.keras.models.load_model(MODEL_PATH)

st.markdown("""
<style>
    .main {background-color: #f7faf7;}
    .hero {
        padding: 1.4rem 1.6rem;
        border-radius: 16px;
        background: linear-gradient(120deg, #e7f5e9, #f3f8e9);
        border: 1px solid #d7ead9;
        margin-bottom: 1.2rem;
    }
    .hero h1 {color: #205b35; margin-bottom: .25rem;}
    .muted {color: #52645a;}
    div.stButton > button {
        background: #247443;
        color: white;
        border-radius: 9px;
        border: 0;
        padding: .55rem 1.2rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🌾 Rice Leaf Disease Detection</h1>
  <div class="muted">Upload a rice leaf image and use a deep-learning model
  to predict which of the three diseases it most closely matches.</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("About the project")
    st.write("A rice leaf image classification project using an Improved MobileNetV2 model.")
    st.markdown("**Classes**")
    for name in CLASS_NAMES:
        st.write("• " + name)
    st.divider()
    st.caption("For educational and demonstration purposes.")

try:
    model = load_trained_model()
except Exception as exc:
    st.error(
        f"Could not load the model file: `{MODEL_PATH}`. "
        "Make sure the trained model is in the same folder as `app.py`."
    )
    st.code("Rice_Leaf_Disease_Website/\\n  app.py\\n  Rice_Leaf_Disease_Model.keras")
    st.stop()

uploaded_file = st.file_uploader(
    "Choose a rice leaf image",
    type=["jpg", "jpeg", "png"],
    help="Upload a clear JPG or PNG image."
)

if uploaded_file is None:
    st.info("Upload an image to begin.")
else:
    try:
        image = Image.open(uploaded_file).convert("RGB")
        left, right = st.columns([1, 1], gap="large")

        with left:
            st.subheader("Uploaded image")
            st.image(image, use_container_width=True)

        with right:
            st.subheader("Prediction")
            if st.button("Detect disease", type="primary", use_container_width=True):
                # Match the notebook's preprocessing: preserve aspect ratio,
                # pad to a square with white, then scale pixels to [0, 1].
                prepared = ImageOps.pad(
                    image,
                    (224, 224),
                    method=Image.Resampling.LANCZOS,
                    color=(255, 255, 255)
                )
                image_array = np.asarray(prepared, dtype=np.float32) / 255.0
                image_array = np.expand_dims(image_array, axis=0)

                with st.spinner("Analyzing image..."):
                    probabilities = model.predict(image_array, verbose=0)[0]

                predicted_index = int(np.argmax(probabilities))
                confidence = float(probabilities[predicted_index]) * 100

                st.success(f"Predicted disease: **{CLASS_NAMES[predicted_index]}**")
                st.metric("Model confidence", f"{confidence:.2f}%")

                probability_table = pd.DataFrame({
                    "Disease": CLASS_NAMES,
                    "Probability (%)": probabilities * 100
                }).sort_values("Probability (%)", ascending=False)

                st.markdown("**Class-wise probabilities**")
                st.bar_chart(
                    probability_table.set_index("Disease"),
                    y="Probability (%)"
                )
                st.dataframe(
                    probability_table.style.format({"Probability (%)": "{:.2f}%"}),
                    hide_index=True,
                    use_container_width=True
                )
                st.caption(
                    "Confidence is the model's predicted probability, not a guarantee "
                    "of correctness. Confirm important crop-health decisions with an "
                    "agricultural expert."
                )
    except Exception as exc:
        st.error(f"Unable to process this image: {exc}")

st.divider()
st.caption("Rice Leaf Disease Detection • Deep Learning Project")
