import cv2
import time

from modules.gaze_module import estimate_gaze
from modules.object_module import detect_objects
from modules.audio_module import AudioDetector
from modules.face_recognition import recognize_faces
from modules.behavior_module import calculate_score
from utils import logger

# CAMERA
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

for _ in range(20):
    cap.read()
    time.sleep(0.05)

if not cap.isOpened():
    print("Camera not working")
    exit()

# AUDIO
audio_detector = AudioDetector()

# TRACKING
violations = {
    "no_face": 0.0,
    "looking_away": 0.0,
    "phone_detected": 0.0,
    "talking": 0.0,
    "multiple_people": 0.0,
    "unknown_person": 0.0
}

frame_count = 0
prev_time = time.time()

phone_last_detected = 0
phone_hold_time = 2

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    current_time = time.time()
    delta_time = current_time - prev_time
    prev_time = current_time

    frame_count += 1
    frame_width = frame.shape[1]

    # -------- FACE RECOGNITION --------
    face_locations, face_names = recognize_faces(frame)

    no_face = len(face_names) == 0
    multiple_people = len(face_names) > 1
    unknown_person = "unknown" in face_names

    for (top, right, bottom, left), name in zip(face_locations, face_names):
        color = (0,255,0) if name == "Shashwath" else (0,0,255)
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv2.putText(frame, name, (left, top-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    # -------- GAZE --------
    gaze = estimate_gaze(face_locations, frame_width)
    looking_away = (gaze != "Center" and gaze != "No Face")

    cv2.putText(frame, f"Gaze: {gaze}", (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,0), 2)

    # -------- PHONE --------
    if frame_count % 20 == 0:
        objects = detect_objects(frame)

        phone_keywords = ["cell phone", "mobile", "phone", "remote"]

        detected = any(
            any(k in obj.lower() for k in phone_keywords)
            for obj in objects
        )

        if detected:
            phone_last_detected = time.time()
            phone_detected = True
        else:
            phone_detected = False
    else:
        phone_detected = False

    if time.time() - phone_last_detected < phone_hold_time:
        phone_detected = True

    if phone_detected:
        cv2.putText(frame, "Phone Detected!", (10,140),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

    # -------- AUDIO --------
    talking = audio_detector.is_talking()

    if talking:
        cv2.putText(frame, "Talking Detected!", (10,180),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

    # -------- EVENTS --------
    events = {
        "no_face": no_face,
        "looking_away": looking_away,
        "phone_detected": phone_detected,
        "talking": talking,
        "multiple_people": multiple_people,
        "unknown_person": unknown_person
    }

    for key, value in events.items():
        if value:
            violations[key] += delta_time
            logger.log_event(f"{key} detected at {current_time}")

    # -------- DISPLAY --------
    y = 220
    for key, value in violations.items():
        cv2.putText(frame, f"{key}: {value:.1f}s", (10, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
        y += 25

    if multiple_people:
        cv2.putText(frame, "Multiple People!", (10, 400),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

    if unknown_person:
        cv2.putText(frame, "Unknown Person!", (10, 430),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

    cv2.imshow("AI Virtual Invigilator", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# CLEANUP
audio_detector.stop()
cap.release()
cv2.destroyAllWindows()

# REPORT
print("\n=== FINAL REPORT ===")
for key, value in violations.items():
    print(f"{key}: {value:.2f} seconds")