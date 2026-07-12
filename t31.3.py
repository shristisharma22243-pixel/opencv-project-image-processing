import cv2
import numpy as np

img = cv2.imread("my photo.jpg")

# Define the three vertices of the triangle
pts = np.array([[150, 50], [50, 250], [250, 250]], np.int32)
pts = pts.reshape((-1, 1, 2))

# Draw the triangle
cv2.polylines(img, [pts], True, (0, 0, 255), 3)

# Add text
cv2.putText(img, "it's me", (70, 280),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7,
            (255, 255, 255), 2)

# Display the image
cv2.imshow("Triangle image is", img)
cv2.waitKey(0)
cv2.destroyAllWindows()