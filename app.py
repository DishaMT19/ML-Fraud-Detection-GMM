from flask import Flask, render_template, request
import numpy as np
from sklearn.mixture import GaussianMixture
from PIL import Image
import matplotlib.pyplot as plt
import base64
from io import BytesIO
import os

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB limit

def extract_palette(image_path, n_colors=5):
    img = Image.open(image_path).convert("RGB")
    img = img.resize((200, 200))  # Reduce size for faster processing

    data = np.array(img).reshape(-1, 3)

    # Train GMM for color clustering
    gmm = GaussianMixture(n_components=n_colors, random_state=42)
    gmm.fit(data)

    colors = np.clip(gmm.means_.astype(int), 0, 255)

    # Sort colors by brightness for better visual appeal
    colors = sorted(colors, key=lambda c: c[0]*0.299 + c[1]*0.587 + c[2]*0.114)

    # Create palette image
    palette_img = np.zeros((120, 600, 3), dtype=np.uint8)
    block_width = 600 // n_colors

    for i, color in enumerate(colors):
        palette_img[:, i*block_width:(i+1)*block_width] = color

    # Convert palette to base64
    buffer = BytesIO()
    plt.imsave(buffer, palette_img.astype("uint8"), format='png')
    buffer.seek(0)
    palette_b64 = base64.b64encode(buffer.read()).decode("utf-8")

    return colors, palette_b64


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["image"]
    if file.filename == "":
        return "No file selected."

    # Check file extension
    allowed_extensions = {'jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp'}
    if '.' not in file.filename or file.filename.rsplit('.', 1)[1].lower() not in allowed_extensions:
        return "Invalid file type. Please upload an image file."

    file_path = "uploaded.jpg"
    file.save(file_path)

    colors, palette_b64 = extract_palette(file_path)

    # Clean up uploaded file
    if os.path.exists(file_path):
        os.remove(file_path)

    return render_template("result.html", colors=colors, palette_b64=palette_b64)


if __name__ == "__main__":
    app.run(debug=True)