import cv2

detector = cv2.QRCodeDetector()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    data, points, _ = detector.detectAndDecode(frame)

    if points is not None:
        points = points.astype(int)

        for i in range(4):
            cv2.line(
                frame,
                tuple(points[0][i]),
                tuple(points[0][(i + 1) % 4]),
                (0, 255, 0),
                2
            )

        if data:
            cv2.putText(
                frame,
                data,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 0),
                2
            )

    cv2.imshow("QR Code Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
