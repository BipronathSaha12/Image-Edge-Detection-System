import cv2
import numpy as np
import matplotlib.pyplot as plt

def main():
    path = "image.jpeg"  # Replace with your image path
    
    image = cv2.imread(path)
    if image is None:
        print("Error: Image not found.")
        return
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    #Gaussian Blur to reduce noise
    blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)
    #Canny Edge Detection
    edges = cv2.Canny(blurred_image, 50, 150)
    
    #Display the original and edge-detected images
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.title("Original Image")
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.subplot(1, 2, 2)
    plt.title("Edge Detected Image")
    plt.imshow(edges, cmap='gray')
    plt.show()
    
if __name__ == "__main__":
    main()
