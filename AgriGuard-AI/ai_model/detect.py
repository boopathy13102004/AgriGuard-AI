import torch
from pathlib import Path

def run_detection(weights="best.pt", source=0, conf=0.5):
    model = torch.hub.load('ultralytics/yolov5', 'custom', path=weights)
    results = model(source, conf_thres=conf)
    results.print()
    results.show()  # opens a window with detection preview
    results.save(save_dir=Path("runs/detect"))
    return results

if __name__ == "__main__":
    print("🔍 Running YOLOv5 Detection...")
    run_detection()
