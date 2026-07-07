import cv2

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def recognize_faces(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    names = []
    face_locations = []

    for (x, y, w, h) in faces:
        roi = gray[y:y+h, x:x+w]

        label, confidence = recognizer.predict(roi)

        # Adjust threshold 
        if confidence < 70:
            name = "Shashwath"
        else:
            name = "unknown"

        names.append(name)
        face_locations.append((y, x+w, y+h, x))

    return face_locations, names