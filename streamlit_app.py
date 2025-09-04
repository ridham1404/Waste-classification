import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image

# ✅ Page config must be first Streamlit command
st.set_page_config(page_title="♻ Waste Classification App", page_icon="🗑", layout="centered")

# Load model once
@st.cache_resource
def load_waste_model():
    return load_model("waste_model.h5")

model = load_waste_model()

# Class names (as per dataset structure)
class_labels = ["Organic", "Recyclable"]

# App title
st.title("♻ Waste Classification using Deep Learning")
st.write("Upload an image of waste and the model will classify it as **Organic** or **Recyclable**.")

# File uploader
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Show uploaded image
    img = Image.open(uploaded_file).convert("RGB")
    st.image(img, caption="Uploaded Image", use_column_width=True)

    # Preprocess image
    img_resized = img.resize((224, 224))
    img_array = image.img_to_array(img_resized)
    img_array = np.expand_dims(img_array, axis=0) / 255.0  # normalize

    # Prediction
    preds = model.predict(img_array)
    class_idx = np.argmax(preds[0])
    confidence = preds[0][class_idx] * 100

    # Display result
    st.subheader(f"Prediction: **{class_labels[class_idx]}** ✅")
    st.write(f"Confidence: {confidence:.2f}%")
