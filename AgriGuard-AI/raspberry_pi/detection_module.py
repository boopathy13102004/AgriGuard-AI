import torch
import cv2

# Load YOLOv5 model (make sure best.pt is in the same folder)
model = torch.hub.load('ultralytics/yolov5', 'yolov5s')  # uses default weights

def detect_animals():
    cap = cv2.VideoCapture(0)  # laptop webcam
    ret, frame = cap.read()
    if not ret:
        print("❌ Could not access camera.")
        return None

    results = model(frame)
    detections = results.pandas().xyxy[0]
    detected_classes = detections['name'].tolist()

    if detected_classes:
        print(f"🐾 Detected: {detected_classes}")
        results.show()
        cap.release()
        return detected_classes
    else:
        cap.release()
        return None
