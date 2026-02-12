from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
import sys

def get_dominant_color(image_path, k=1):
    try:
        img = Image.open(image_path)
        img = img.resize((100, 100))  # Resize for speed
        # Convert to RGBA to handle transparency if PNG
        img = img.convert("RGBA")
        
        # Get pixels
        pixels = np.array(img)
        
        # Filter out transparent pixels
        valid_pixels = []
        for row in pixels:
            for pixel in row:
                if pixel[3] > 128: # Alpha threshold
                    valid_pixels.append(pixel[:3])
        
        if not valid_pixels:
            print("No opaque pixels found.")
            return

        kmeans = KMeans(n_clusters=k)
        kmeans.fit(valid_pixels)
        
        dominant_color = kmeans.cluster_centers_[0].astype(int)
        print(f"Dominant Color (RGB): {dominant_color}")
        print(f"Dominant Color (Hex): #{dominant_color[0]:02x}{dominant_color[1]:02x}{dominant_color[2]:02x}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        get_dominant_color(sys.argv[1])
    else:
        print("Usage: python extract_color.py <image_path>")
