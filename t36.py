import cv2
import time

# Open the video
cap = cv2.VideoCapture("fastcar2.mp4")

# Check if video opened successfully
if not cap.isOpened():
    print("Error: Cannot open video.")
    exit()

# Read and display frames
while True:
    ret, frame = cap.read()

    if not ret:
        print("End of video.")
        break

    # Display the frame
    cv2.imshow("Car Video", frame)

    # Wait for 3 seconds before showing the next frame
    time.sleep(3)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()