import cv2

img2 = cv2.imread("my photo.jpg")
img2 = cv2.circle(img2, (400,150), 100, (255,0,0), 3)

cv2.putText(img2, "it's me", (70,280), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

cv2.imshow("Circle image is", img2)
cv2.waitKey(0)
cv2.destroyAllWindows()