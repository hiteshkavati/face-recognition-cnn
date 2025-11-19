# Face Recognition using CNN and OpenCV

A real-time face recognition system built with Python, OpenCV, and a Convolutional Neural Network (CNN).  
This project lets you capture face images from your webcam, train a custom model, and recognize faces in real time.

---

## 🚀 Features

- Capture face images for multiple people using the webcam.
- Automatically build a labeled face dataset (`faces_dataset/`).
- Train a CNN classifier on the collected face images.
- Real-time face detection using Haar cascades.
- Real-time face recognition with confidence scores.
- Marks faces as **Unknown** when confidence is low.

---

## 🧠 Technologies Used

- **Python**
- **OpenCV** – webcam access, image processing, face detection (Haar cascades)
- **TensorFlow / Keras** – CNN model building, training, saving/loading
- **NumPy** – numerical operations and image arrays
- **scikit-learn**
  - `train_test_split` – train/test data splitting
  - `LabelEncoder` – label encoding
- **Deep Learning Concepts**
  - Convolutional Neural Networks (CNNs)
  - ReLU activation
  - Softmax output
  - Dropout regularization
  - Data normalization
  - One-hot encoding

---

## ⚙️ How It Works (High-Level)

1. **Capture Faces**
   - Use your webcam to capture multiple face images for each person.
   - Detected faces are cropped, resized to `128x128`, and saved in `faces_dataset/<person_name>/`.

2. **Train Model**
   - All images from `faces_dataset/` are loaded.
   - Images are normalized and labels are encoded and one-hot encoded.
   - Data is split into train and test sets.
   - A CNN is trained to classify each face into one of the known persons.
   - The trained model is saved as `face_recognition_model.h5`.

3. **Recognize Faces (Real-Time)**
   - The saved model is loaded.
   - Webcam frames are processed in real time.
   - Faces are detected using Haar cascades.
   - Each face is passed through the CNN.
   - The predicted class with the highest probability is shown with a confidence score.
   - If confidence is below a threshold (e.g. 0.6), the face is labeled as `Unknown`.

---

## 📁 Folder Structure

Example structure:

```text
face-recognition-cnn/
├── face_recognition.py       # Main script with menu (capture/train/recognize)
├── faces_dataset/            # Auto-created dataset folder
│   ├── Person1/
│   │   ├── 0.jpg
│   │   ├── ...
│   ├── Person2/
│   │   ├── 0.jpg
│   │   ├── ...
├── face_recognition_model.h5 # Saved model (created after training)
├── requirements.txt
└── README.md
