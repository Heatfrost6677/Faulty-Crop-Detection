# 🧠 Image-Based Multi-Class Classification Using CNN-SVM Hybrid Model

This project implements a **hybrid deep learning model** combining a **Convolutional Neural Network (CNN)** for feature extraction and a **Support Vector Machine (SVM)** for classification.  
The model is designed to classify images into **six distinct categories**, leveraging TensorFlow, Keras, and Scikit-learn for end-to-end training, feature extraction, and evaluation.

---

## 🚀 Project Overview

This project demonstrates an efficient image classification pipeline that integrates the strengths of **CNNs** (feature extraction) and **SVMs** (robust classification).  
Through extensive **data preprocessing**, **augmentation**, and **model optimization**, the hybrid approach achieved a **weighted F1-score of 0.99** and **over 95% accuracy** on the test set.

---

## 🧩 Key Features

- 📁 Image data loaded and preprocessed using TensorFlow’s `image_dataset_from_directory`
- 🔄 Data augmentation for improved generalization (random flipping, rotation)
- 🧠 Custom CNN architecture with ReLU activations and MaxPooling layers
- ⚙️ SVM classifier trained on extracted CNN features
- 📊 Evaluation metrics include confusion matrix, F1-score, and accuracy
- 📈 Visualization of training/validation accuracy and loss curves

---

## 🏗️ Model Architecture

**Convolutional Neural Network (Feature Extractor):**
- 5 Convolutional Layers (each followed by ReLU and MaxPooling)
- Flatten Layer
- Dense Layer (64 neurons, ReLU activation)
- Output Layer (Softmax activation for 6 classes)

**Classifier:**
- Support Vector Machine (SVM) with RBF kernel trained on CNN feature embeddings

---

## 📦 Tech Stack

- **Language:** Python  
- **Frameworks & Libraries:** TensorFlow, Keras, Scikit-learn, NumPy, Matplotlib  
- **Environment:** Jupyter Notebook  

---

## 📊 Results

| Metric | Value |
|--------|--------|
| **Test Accuracy** | 95%+ |
| **Weighted F1-Score** | 0.99 |
| **Confusion Matrix** | Demonstrates high class-wise precision and recall |

---

## 🧮 Training Details

- **Input Image Size:** 256×256×3  
- **Batch Size:** 32  
- **Epochs:** 40  
- **Optimizer:** Adam  
- **Loss Function:** Sparse Categorical Crossentropy  

---

## 📈 Visualizations

- **Training & Validation Accuracy/Loss Curves**
- **Confusion Matrix**
- **Sample Predictions** with Actual Labels and Confidence Scores

---

## 🧪 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/Heatfrost6677/Faulty-Crop-Detection/
   cd <your-repo-name>
