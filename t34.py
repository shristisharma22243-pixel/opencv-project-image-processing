import cv2

# Read image
img = cv2.imread("images.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Reduce noise
blur = cv2.GaussianBlur(gray, (5,5), 0)

# Apply Otsu Threshold
_, thresh = cv2.threshold(blur, 0, 255,
                          cv2.THRESH_BINARY + cv2.THRESH_OTSU)

cv2.imshow("Threshold", thresh)

cv2.imwrite("threshold_images.jpg", thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()