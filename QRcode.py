import cv2

# Open webcam
cap = cv2.VideoCapture(0)

# QR Code detector
detector = cv2.QRCodeDetector()
print("press'q to exit the live sacnner loop")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Detect and decode QR code
    data, bbox, _ = detector.detectAndDecode(frame)

    if bbox is not None:
        # Draw bounding box
        n = len(bbox)
        for i in range(n):
            pt1 = tuple(map(int, bbox[0][i]))
            pt2 = tuple(map(int, bbox[0][(i + 1) % n]))
            cv2.line(frame, pt1, pt2, (0, 255, 0), 2)

        # Display decoded data
        if data:
            cv2.putText(frame, f"QR: {data}", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                        (0, 0, 255), 2)

            print("QR Code:", data)

    cv2.imshow("QR Code Scanner", frame)

    # Press q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()