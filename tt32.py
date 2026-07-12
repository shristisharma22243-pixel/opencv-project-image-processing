import cv2

# Read image
img = cv2.imread("my photo.jpg")


blur = cv2.GaussianBlur(img, (15,15), 0)


resize = cv2.resize(img, (300,300))

rotate = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Show all images
cv2.imshow("Original", img)
cv2.imshow("Blur Image", blur)
cv2.imshow("Resize Image", resize)
cv2.imshow("Rotate Image", rotate)

cv2.waitKey(0)
cv2.destroyAllWindows()