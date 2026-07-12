import cv2
img = cv2.imread("my photo.jpg")
img = cv2.line(img,(50,50),(250,250),(250,0,0),3)
cv2.putText(img, "it's me", (70,280), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
cv2.imshow("Line image is",img)
cv2.waitKey(0)
cv2.destroyAllWindows()