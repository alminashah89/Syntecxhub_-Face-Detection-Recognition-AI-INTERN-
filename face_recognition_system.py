import cv2
import face_recognition
import os
import numpy as np

# ========== Load Dataset ==========
path = "dataset"
images = []
classNames = []

for file in os.listdir(path):
    img = cv2.imread(f"{path}/{file}")
    images.append(img)
    classNames.append(os.path.splitext(file)[0])

print("People Loaded:", classNames)

# ========== Encode Faces ==========
def findEncodings(images):
    encodeList = []

    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encodes = face_recognition.face_encodings(img)

        if encodes:
            encodeList.append(encodes[0])

    return encodeList

encodeListKnown = findEncodings(images)
print("Encoding Complete ✅")

# ========== Start Webcam ==========
cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    # Resize for speed
    imgSmall = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgSmall = cv2.cvtColor(imgSmall, cv2.COLOR_BGR2RGB)

    # Detect faces
    facesCurFrame = face_recognition.face_locations(imgSmall)
    encodesCurFrame = face_recognition.face_encodings(imgSmall, facesCurFrame)

    for encodeFace, faceLoc in zip(encodesCurFrame, facesCurFrame):

        matches = face_recognition.compare_faces(
            encodeListKnown, encodeFace
        )
        faceDis = face_recognition.face_distance(
            encodeListKnown, encodeFace
        )

        matchIndex = np.argmin(faceDis)

        # If recognized
        if matches[matchIndex]:
            name = classNames[matchIndex].upper()
            color = (0, 255, 0)
        else:
            name = "UNKNOWN"
            color = (0, 0, 255)

        y1, x2, y2, x1 = faceLoc
        y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4

        # Draw box
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
        cv2.rectangle(img, (x1, y2-35), (x2, y2), color, cv2.FILLED)

        # Name label
        cv2.putText(
            img, name, (x1+6, y2-6),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2
        )

    cv2.imshow("Face Recognition System", img)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()