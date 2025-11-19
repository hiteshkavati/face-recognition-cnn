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

🛠️ Setup Instructions
1. Clone the Repository
git clone https://github.com/hiteshkavati/face-recognition-cnn.git
cd face-recognition-cnn

2. Create and Activate a Virtual Environment (Optional but Recommended)
python -m venv venv
# Windows (Git Bash/PowerShell)
source venv/Scripts/activate
# or
venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

▶️ How to Run

The script provides a simple menu with three options:

1. Capture Faces
2. Train Model
3. Recognize Faces


Run the main Python file:

python face_recognition.py

1️⃣ Capture Faces

Choose option 1 in the menu.

Enter the person’s name (e.g. Hitesh).

Look into the webcam. The system:

Detects your face using Haar cascades.

Crops and resizes to 128x128.

Saves ~50 images in faces_dataset/<name>/.

Press q to stop early if needed.

You should repeat this for each person you want to recognize (different names).

2️⃣ Train Model

Choose option 2 in the menu.

The script:

Loads images and labels from faces_dataset/.

Normalizes images and one-hot encodes labels.

Splits data into train/test.

Trains the CNN model for several epochs.

Saves the trained model to face_recognition_model.h5.

A label map is printed, showing which label index corresponds to which person.

3️⃣ Recognize Faces (Real-Time)

Choose option 3 in the menu.

The script:

Loads the dataset to rebuild label_map.

Loads the saved CNN model from face_recognition_model.h5.

Opens the webcam and detects faces in each frame.

For each detected face:

The predicted person’s name and confidence score are shown.

If confidence is low (e.g. < 0.6), it shows Unknown.

Press q to quit the recognition window.

📸 Screenshots (Placeholders)

You can add your own screenshots here later:

screenshots/capture_mode.png

screenshots/training_logs.png

screenshots/recognition_demo.png

Example:

![Capture Faces Demo](screenshots/capture_mode.png)
![Recognition Demo](screenshots/recognition_demo.png)

🚧 Future Improvements

Add data augmentation (rotation, brightness, flips) for better robustness.

Use a deeper CNN or transfer learning (e.g. MobileNet, FaceNet).

Save and load the label map as a JSON file instead of regenerating it.

Add a simple GUI with buttons instead of CLI menu.

Implement automatic threshold tuning based on validation data.

Add support for multiple cameras or IP cameras.
