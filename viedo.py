import cv2

cap = cv2.VideoCapture("car viedo.mp4")

if not cap.isOpened():
    print("Error: could not open video file")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("video", frame)

    if cv2.waitKey(1) & 0xFF == ord('k'):
        break

cap.release()
cv2.destroyAllWindows()