import cv2
import os

# Create dataset folder if not exists
dataset_path = "dataset"
os.makedirs(dataset_path, exist_ok=True)

name = input("Enter Person Name: ")

cap = cv2.VideoCapture(0)
count = 0

print("Press 'S' to capture images | ESC to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Capture Faces", frame)
    key = cv2.waitKey(1)

    # Save image
    if key == ord('s'):
        img_name = f"{dataset_path}/{name}_{count}.jpg"
        cv2.imwrite(img_name, frame)
        print(f"Saved: {img_name}")
        count += 1

    # Exit
    elif key == 27:
        break

cap.release()
cv2.destroyAllWindows()