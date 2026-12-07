import streamlit as st
import numpy as np
from PIL import Image
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Image Color Extractor", page_icon="🎨", layout="wide")

def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(int(rgb[0]), int(rgb[1]), int(rgb[2])).upper()

def extract_colors(image, num_colors=5):
    # Speed ke liye image resize karna
    img = image.convert("RGB")
    img_small = img.resize((150, 150))
    pixels = np.array(img_small).reshape(-1, 3)

    # K-Means Clustering se dominant colors nikalna
    kmeans = KMeans(n_clusters=num_colors, random_state=42, n_init=10)
    labels = kmeans.fit_predict(pixels)
    colors = kmeans.cluster_centers_

    # Har color ka percentage share calculate karna
    counts = np.bincount(labels)
    total_pixels = len(labels)
    percentages = (counts / total_pixels) * 100

    # Percentage ke hisaab se sort karna (highest first)
    sorted_indices = np.argsort(percentages)[::-1]
    sorted_colors = colors[sorted_indices]
    sorted_percentages = percentages[sorted_indices]

    return sorted_colors, sorted_percentages

st.title("🎨 AI Dominant Color Palette Extractor")
st.write("Upload any image (logo, product photo, artwork, or UI design) to extract its **most dominant colors** and **HEX codes** using **K-Means Machine Learning**.")

col_left, col_right = st.columns([1, 1.2])

with col_left:
    uploaded_file = st.file_uploader("🖼️ Upload an Image (JPG, PNG, WEBP)", type=["jpg", "jpeg", "png", "webp"])
    num_colors = st.slider("Number of Colors to Extract:", min_value=3, max_value=8, value=5)

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)

with col_right:
    if uploaded_file is not None:
        with st.spinner("Analyzing image pixels with K-Means AI..."):
            colors, percentages = extract_colors(image, num_colors)
            hex_codes = [rgb_to_hex(c) for c in colors]

        st.subheader("✨ Extracted Color Palette")
        
        # Visual Color Swatches
        swatch_cols = st.columns(num_colors)
        for idx, col in enumerate(swatch_cols):
            with col:
                st.markdown(
                    f"""
                    <div style="background-color:{hex_codes[idx]}; height:110px; border-radius:10px; border:1px solid #ddd;"></div>
                    <p style="text-align:center; font-weight:bold; margin-top:8px; margin-bottom:2px;">{hex_codes[idx]}</p>
                    <p style="text-align:center; color:gray; font-size:13px;">{percentages[idx]:.1f}%</p>
                    """,
                    unsafe_allow_html=True
                )

        st.divider()
        st.subheader("📊 Color Distribution Chart")
        
        # Horizontal Bar Chart
        fig, ax = plt.subplots(figsize=(7, 2.8))
        y_pos = np.arange(len(hex_codes))
        ax.barh(y_pos, percentages, color=hex_codes, edgecolor="black", height=0.6)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(hex_codes, fontweight="bold")
        ax.invert_yaxis()
        ax.set_xlabel("Image Coverage (%)")
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        st.pyplot(fig)
    else:
        st.info("👈 Upload an image on the left to generate its AI color palette!")