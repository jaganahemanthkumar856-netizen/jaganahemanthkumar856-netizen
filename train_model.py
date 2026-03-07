import face_recognition
import os
import pickle

dataset_path = "dataset"

known_encodings = []
known_names = []

for student_name in os.listdir(dataset_path):
    student_folder = os.path.join(dataset_path, student_name)

    for image_name in os.listdir(student_folder):
        image_path = os.path.join(student_folder, image_name)
        image = face_recognition.load_image_file(image_path)

        encodings = face_recognition.face_encodings(image)

        if encodings:
            known_encodings.append(encodings[0])
            known_names.append(student_name)

# Save encodings
with open("encodings.pkl", "wb") as f:
    pickle.dump((known_encodings, known_names), f)

print("Training Complete ✅")