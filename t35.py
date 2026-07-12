import cv2
import numpy as np

# Read image
img = cv2.imread("sunflower.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply threshold to separate foreground
_, binary = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

# Create kernel
kernel = np.ones((5,5), np.uint8)

# Increase foreground (Dilation)
dilation = cv2.dilate(binary, kernel, iterations=1)

# Decrease foreground (Erosion)
erosion = cv2.erode(binary, kernel, iterations=1)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Binary Image", binary)
cv2.imshow("Increase Foreground (Dilation)", dilation)
cv2.imshow("Decrease Foreground (Erosion)", erosion)

cv2.waitKey(0)
cv2.destroyAllWindows()