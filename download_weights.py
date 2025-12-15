"""
Download pre-trained Mask R-CNN COCO weights for demonstration.
This provides general object detection capabilities as a fallback.
"""
import os
import urllib.request

def download_coco_weights():
    weights_dir = "models"
    weights_path = os.path.join(weights_dir, "mask_rcnn_coco.h5")
    
    if os.path.exists(weights_path):
        print(f"Weights already exist at {weights_path}")
        return weights_path
    
    os.makedirs(weights_dir, exist_ok=True)
    
    url = "https://github.com/matterport/Mask_RCNN/releases/download/v2.0/mask_rcnn_coco.h5"
    print(f"Downloading Mask R-CNN COCO weights...")
    print(f"From: {url}")
    print(f"To: {weights_path}")
    print("This may take a few minutes (approx. 246 MB)...")
    
    urllib.request.urlretrieve(url, weights_path)
    print("Download complete!")
    return weights_path

if __name__ == "__main__":
    download_coco_weights()
