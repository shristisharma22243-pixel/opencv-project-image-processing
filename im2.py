import cv2
image = cv2.imread('images.jpg')
cv2.rectangle(image,(5,5),(220,220),(255,0,0),2)
cv2.imshow("image",image)
cv2.waitKey(0)
cv2.destroyAllWindows()