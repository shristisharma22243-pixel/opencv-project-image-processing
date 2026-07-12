import cv2
src = cv2.imread(r'images.jpg')
gray_image = cv2.cvtColor(src,cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale Image",gray_image)
cv2.waitKey(0)
cv2.destroyAllWindows()