# AI-Specific Python Concepts

# NumPy for numerical computing
import numpy as np

arr = np.array([1, 2, 3])
print("NumPy array:", arr)
print("Mean:", np.mean(arr))

# Pandas for data manipulation
import pandas as pd

data = {'Name': ['Alice', 'Bob'], 'Age': [25, 30]}
df = pd.DataFrame(data)
print("\nPandas DataFrame:")
print(df)

# Matplotlib for visualization
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.plot(x, y)
plt.title("Sine Wave")
# plt.show()  # Uncomment to display plot

# scikit-learn for machine learning
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target)
clf = RandomForestClassifier()
clf.fit(X_train, y_train)
print("\nModel Accuracy:", clf.score(X_test, y_test))

# TensorFlow/Keras for deep learning
try:
    import tensorflow as tf
    from tensorflow import keras
    
    mnist = keras.datasets.mnist
    (x_train, y_train), (x_test, y_test) = mnist.load_data()
    x_train, x_test = x_train / 255.0, x_test / 255.0
    
    model = keras.Sequential([
        keras.layers.Flatten(input_shape=(28, 28)),
        keras.layers.Dense(128, activation='relu'),
        keras.layers.Dense(10)
    ])
    
    model.compile(optimizer='adam',
                  loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
                  metrics=['accuracy'])
    
    print("\nTensorFlow/Keras MNIST model built successfully")
except ImportError:
    print("\nTensorFlow not installed")

# PyTorch for deep learning
try:
    import torch
    import torch.nn as nn
    
    class SimpleNN(nn.Module):
        def __init__(self):
            super().__init__()
            self.fc = nn.Linear(10, 2)
        
        def forward(self, x):
            return self.fc(x)
    
    print("\nPyTorch model defined successfully")
except ImportError:
    print("\nPyTorch not installed")
