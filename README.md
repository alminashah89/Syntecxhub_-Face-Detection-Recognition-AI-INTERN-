# Face Detection & Recognition System 👤

This project is a **Face Detection & Recognition System** developed using **Python, OpenCV, and face_recognition** as part of my internship experience. as a AI INTERN 
The system can detect faces in images/videos and recognize known individuals from a dataset.

---

## 📌 Features

* Detect faces in real-time (webcam) or images
* Recognize multiple faces simultaneously
* Draw bounding boxes with names
* Add new people dynamically to the dataset
* Works with both images and live camera feed

---

## 🧠 Technologies Used

* Python 3.10
* OpenCV
* face_recognition
* dlib
* NumPy
* Matplotlib

---

## 📂 Project Structure

```
FaceRecognitionProject/
│
├── dataset/                     # Known face images
│     person1/
│     person2/
│
├── capture_faces.py             # Capture new faces from webcam
├── face_recognition_system.py  # Main recognition system
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Create Conda Environment

```
conda create -n facedetect python=3.10
conda activate facedetect
```

### 2️⃣ Install Dependencies

```
conda install -c conda-forge dlib
pip install face_recognition opencv-python numpy matplotlib
```

---

## ▶️ How to Run

### Capture Faces

```
python capture_faces.py
```

* Enter person name
* Webcam will open
* Press **Q** to stop capturing

Images will be saved in the dataset folder.

---

### Run Face Recognition

```
python face_recognition_system.py
```

* Enter the test image path when prompted
* System will detect and recognize faces

---

## 🖼️ Output

* Bounding boxes drawn around faces
* Recognized names displayed above faces
* Unknown faces labeled as **UNKNOWN**

---

## 📊 Use Cases

* Attendance systems
* Security surveillance
* Smart access control
* AI-based identity verification

---

## 🎓 Internship Project

This project was developed as part of my internship, where I worked on **Computer Vision and AI-based real-world applications**.

---

## 📌 Future Improvements

* Real-time attendance logging
* GUI interface
* Cloud database integration
* Mobile camera support

---

## 🙌 Acknowledgment

Thanks to my internship mentors and learning resources that guided me in building this project.

---

⭐ If you like this project, don’t forget to star the repository!
