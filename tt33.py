import cv2
img = cv2.imread("my photo.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 50, 50)

cv2.imshow("Edge Detection", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()