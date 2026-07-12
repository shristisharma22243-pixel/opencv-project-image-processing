import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('car.jpg')
gray_image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)  
_,thresh_binary = cv2.threshold(gray_image,120,255,cv2.THRESH_BINARY)

def show_image(img, title):
    plt.imshow(img, cmap='gray')
    plt.title(title)
    plt.axis('off')
    plt.show()


show_image(gray_image,'grayscale image')
show_image(thresh_binary,'binary threshold')