import tkinter as tk
from PIL import Image, ImageDraw, ImageOps
import numpy as np
import tensorflow as tf

# Load or train a model
def create_model():
    model = tf.keras.models.Sequential([
        tf.keras.layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),
        tf.keras.layers.MaxPooling2D(2,2),
        tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
        tf.keras.layers.MaxPooling2D(2,2),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dense(10, activation='softmax')
    ])
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

# Train the model on MNIST if not already saved
def train_or_load_model():
    try:
        model = tf.keras.models.load_model("mnist_model.keras")
        print("Model loaded from disk.")
    except:
        print("Training new model...")
        (x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
        x_train = x_train / 255.0
        x_test = x_test / 255.0
        x_train = x_train.reshape(-1, 28, 28, 1)
        x_test = x_test.reshape(-1, 28, 28, 1)

        model = create_model()
        model.fit(x_train, y_train, epochs=5, validation_data=(x_test, y_test))
        model.save("mnist_model.keras")
    return model

model = train_or_load_model()

# Create Tkinter GUI
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Digit Recognizer")
        self.canvas = tk.Canvas(self, width=280, height=280, bg='white')
        self.canvas.pack()

        self.button_predict = tk.Button(self, text="Predict", command=self.predict_digit)
        self.button_predict.pack()

        self.button_clear = tk.Button(self, text="Clear", command=self.clear_canvas)
        self.button_clear.pack()

        self.label_result = tk.Label(self, text="Draw a digit", font=("Helvetica", 20))
        self.label_result.pack()

        self.canvas.bind("<B1-Motion>", self.draw)
        self.image1 = Image.new("L", (280, 280), color=255)
        self.drawn_image = ImageDraw.Draw(self.image1)

    def draw(self, event):
        x, y = event.x, event.y
        r = 8
        self.canvas.create_oval(x - r, y - r, x + r, y + r, fill='black')
        self.drawn_image.ellipse([x - r, y - r, x + r, y + r], fill=0)

    def clear_canvas(self):
        self.canvas.delete("all")
        self.drawn_image.rectangle([0, 0, 280, 280], fill=255)
        self.label_result.config(text="Draw a digit")

    def predict_digit(self):
        img = self.image1.resize((28, 28))
        img = ImageOps.invert(img)
        img = np.array(img).astype("float32") / 255.0
        img = img.reshape(1, 28, 28, 1)

        prediction = model.predict(img)
        digit = np.argmax(prediction)
        self.label_result.config(text=f"Prediction: {digit}")

# Run the app
if __name__ == "__main__":
    app = App()
    app.mainloop()
