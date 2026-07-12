import cv2
import time

# Load Haar Cascade
haar_cascade = 'cars.xml'
car_cascade = cv2.CascadeClassifier(haar_cascade)

if car_cascade.empty():
    raise Exception("Error loading haar cascade file")

# Load Video
video = 'fast car.mp4'
cap = cv2.VideoCapture(video)

if not cap.isOpened():
    raise Exception("Error opening video file")

car_detected = False
detection_time = None

while cap.isOpened():
    ret, frames = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frames, cv2.COLOR_BGR2GRAY)

    # Detect cars
    cars = car_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)

    # Draw rectangles
    for (x, y, w, h) in cars:
        cv2.rectangle(frames, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Detection logic
    if len(cars) > 0 and not car_detected:
        car_detected = True
        detection_time = time.time()
        print("Car detected!")

    # Show message for 3 seconds
    if car_detected:
        if time.time() - detection_time < 3:
            cv2.putText(frames, "Car Detected!", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        else:
            car_detected = False

    # Show video
    cv2.imshow("Car Detection", frames)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()