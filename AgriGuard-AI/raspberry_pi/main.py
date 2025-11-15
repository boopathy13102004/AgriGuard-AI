from detection_module import detect_animals
from alert_module import send_alert
from deterrent_module import activate_deterrent
import time

def main():
    print("🚜 AgriGuard AI - Smart Crop Protection System")
    while True:
        detected_animals = detect_animals()
        if detected_animals:
            print(f"⚠️ Animal Detected: {detected_animals}")
            send_alert(detected_animals)
            activate_deterrent()
            time.sleep(10)  # pause between detections
        else:
            print("✅ No animals detected... Monitoring continues.")
            time.sleep(3)

if __name__ == "__main__":
    main()
