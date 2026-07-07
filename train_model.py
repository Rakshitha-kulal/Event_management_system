import cv2
import os
import numpy as np

dataset_path = "cv_dataset"

faces = []
labels = []

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

label_id = 0

for filename in os.listdir(dataset_path):
    img_path = os.path.join(dataset_path, filename)

    img = cv2.imread(img_path)
    if img is None:
        continue

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    detected_faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in detected_faces:
        face = gray[y:y+h, x:x+w]
        faces.append(face)
        labels.append(label_id)

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(labels))
recognizer.save("trainer.yml")

print("Training completed using cv_dataset!")