import face_recognition
import cv2

# Load image
image = face_recognition.load_image_file("image2.jpg")

# Find face locations
face_locations = face_recognition.face_locations(image)

print("Number of faces detected:", len(face_locations))

# Draw rectangle around faces
image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

for top, right, bottom, left in face_locations:
    cv2.rectangle(image, (left, top), (right, bottom), (0, 255, 0), 2)

cv2.imshow("Faces", image)
cv2.waitKey(0)
cv2.destroyAllWindows()