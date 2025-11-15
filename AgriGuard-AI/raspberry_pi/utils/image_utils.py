import cv2

def save_frame(frame, path="captured.jpg"):
    cv2.imwrite(path, frame)
    print(f"📸 Saved frame: {path}")
