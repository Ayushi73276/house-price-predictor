# 🎨 AI Dominant Color Palette Extractor

**AI Dominant Color Palette Extractor** is a Computer Vision and Machine Learning web app that analyzes any uploaded image and extracts its most dominant colors along with their exact **HEX codes** and **coverage percentages**.

Using **Unsupervised Machine Learning (K-Means Clustering)**, the app groups thousands of image pixels into distinct color clusters in real time. Designers, developers, and content creators can use this tool to instantly generate ready-to-use color palettes from logos, photos, or artwork.

## ✨ Key Features
- **Instant Color Extraction:** Finds the top 3 to 8 dominant colors from any JPG, PNG, or WEBP image.
- **Ready-to-Copy HEX Codes:** Displays clean visual color cards with exact HEX values.
- **Visual Coverage Chart:** Shows how much area (%) each color occupies in the image.

## 🚀 How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Launch the app: `streamlit run app.py`