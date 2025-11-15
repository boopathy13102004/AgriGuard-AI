from datetime import datetime

def log_event(event, log_file="logs/detections.log"):
    with open(log_file, "a") as f:
        f.write(f"[{datetime.now()}] {event}\n")
    print(f"📝 Logged: {event}")
