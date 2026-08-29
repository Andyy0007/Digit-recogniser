# Digit-recogniser
Digit Recognizer is a machine learning application that recognizes handwritten digits (0–9) using a neural network built with TensorFlow and Keras. The model is trained on the MNIST handwritten digit dataset, where images are converted into numerical arrays using NumPy, normalized, and provided as input to the neural network. 
# 🔢 Handwritten Digit Recognizer

A machine learning application that recognizes handwritten digits **(0–9)** using a neural network built with **TensorFlow and Keras**. The model is trained on the **MNIST dataset** and uses **NumPy** for numerical operations and image preprocessing.

## 📌 Project Overview

The **Handwritten Digit Recognizer** takes an image of a handwritten digit as input and predicts which digit it represents.

The project demonstrates the basic workflow of a deep learning application:

```text
MNIST Dataset
      ↓
Data Preprocessing
      ↓
Image Normalization
      ↓
Neural Network
      ↓
Model Training
      ↓
Model Evaluation
      ↓
Digit Prediction
```

## 🚀 Features

* Recognizes handwritten digits from **0 to 9**
* Uses the **MNIST dataset**
* Built using **TensorFlow and Keras**
* Uses **NumPy** for data manipulation and preprocessing
* Normalizes image pixel values before training
* Trains and evaluates a neural network model
* Can predict digits from new input images

## 🛠️ Technologies Used

| Technology | Purpose                                |
| ---------- | -------------------------------------- |
| Python     | Programming language                   |
| TensorFlow | Machine learning framework             |
| Keras      | Neural network development             |
| NumPy      | Numerical operations and preprocessing |
| MNIST      | Handwritten digit dataset              |

## 📂 Project Structure

```text
digit-recognizer/
│
├── app.py                 # Application / prediction logic
├── model.py               # Neural network model
├── train.py               # Model training script
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
│
└── model/
    └── digit_model.keras  # Trained model
```

> The project structure may vary depending on how the application is implemented.

## 🧠 Dataset

The project uses the **MNIST handwritten digit dataset**.

MNIST contains grayscale images of handwritten digits from **0 to 9**.

Each image is:

```text
28 × 28 pixels
```

The pixel values range from:

```text
0 → 255
```

Before training, the pixel values are normalized:

```python
x_train = x_train / 255.0
x_test = x_test / 255.0
```

This converts the pixel values approximately to:

```text
0 → 1
```

which helps the neural network train more effectively.

## 🏗️ Model

The neural network is built using **Keras** and TensorFlow.

A basic architecture can be:

```text
Input Image
   ↓
28 × 28 pixels
   ↓
Flatten
   ↓
Dense Layer
   ↓
ReLU Activation
   ↓
Output Layer
   ↓
10 Classes (0–9)
```

Example:

```python
import tensorflow as tf
from tensorflow import keras

model = keras.Sequential([
    keras.layers.Flatten(input_shape=(28, 28)),
    keras.layers.Dense(128, activation="relu"),
    keras.layers.Dense(10, activation="softmax")
])
```

The output layer contains **10 neurons**, representing digits:

```text
0 1 2 3 4 5 6 7 8 9
```

The model selects the digit with the highest predicted probability.

## 📦 Installation

Clone the repository:

```bash
git clone <your-repository-url>
```

Navigate to the project:

```bash
cd digit-recognizer
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```powershell
.\venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 📋 Requirements

Example `requirements.txt`:

```text
tensorflow
numpy
```

If your application uses additional libraries such as Flask, Streamlit, Pillow, or Matplotlib, add them to `requirements.txt`.

## ▶️ Train the Model

Run the training script:

```bash
python train.py
```

The script will:

1. Load the MNIST dataset
2. Preprocess the images
3. Normalize pixel values
4. Build the neural network
5. Train the model
6. Evaluate the model
7. Save the trained model

## ▶️ Run the Application

If the application uses a normal Python script:

```bash
python app.py
```

If the application is built using Streamlit:

```bash
streamlit run app.py
```

The application will provide a local URL that can be opened in a browser.

## 🔍 Prediction Process

When a new handwritten digit is provided:

```text
Input Image
     ↓
Resize to 28 × 28
     ↓
Convert to NumPy Array
     ↓
Normalize Pixel Values
     ↓
Pass to Trained Model
     ↓
Calculate Probabilities
     ↓
Predicted Digit
```

For example:

```text
Input: Handwritten "7"

Model Prediction:

0 → 0.00
1 → 0.00
2 → 0.01
3 → 0.00
4 → 0.00
5 → 0.00
6 → 0.01
7 → 0.96
8 → 0.01
9 → 0.01

Prediction: 7
```

## 📊 Model Evaluation

The model can be evaluated using the MNIST test dataset:

```python
loss, accuracy = model.evaluate(x_test, y_test)

print("Test Accuracy:", accuracy)
```

The accuracy depends on the neural network architecture and training configuration.

## 💡 What I Learned

Through this project, I learned:

* Basics of neural networks
* Image preprocessing
* NumPy arrays and numerical operations
* TensorFlow and Keras
* Model training and evaluation
* Classification problems
* Working with the MNIST dataset
* Saving and loading trained machine learning models
* Making predictions using a trained model

## 🔮 Future Improvements

Possible improvements include:

* Add a web-based drawing canvas
* Allow users to draw digits using a mouse
* Improve model accuracy using CNN
* Add real-time prediction
* Deploy the application using Docker
* Deploy the application to AWS
* Create a REST API for digit prediction
* Add a user-friendly UI

## 📜 License

This project is created for learning and educational purposes.

---

### 👨‍💻 Author

**Anadi Mishra**

Built using **Python, TensorFlow, Keras and NumPy**.

