import cv2
import numpy as np

# Read image
img = cv2.imread("images.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Blur
blur = cv2.GaussianBlur(gray, (5,5), 0)

# Threshold
_, thresh = cv2.threshold(blur, 0, 255,
                          cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Find contours
contours, _ = cv2.findContours(thresh,
                               cv2.RETR_EXTERNAL,
                               cv2.CHAIN_APPROX_SIMPLE)

# Draw circles around small noisy regions
for cnt in contours:

    area = cv2.contourArea(cnt)

    if area < 150:

        (x, y), radius = cv2.minEnclosingCircle(cnt)

        center = (int(x), int(y))

        radius = int(radius)

        cv2.circle(img, center, radius + 5, (0,0,255), 2)

cv2.imshow("Noise Marked", img)

cv2.imwrite("noise_marked.jpg", img)

cv2.waitKey(0)
cv2.destroyAllWindows()