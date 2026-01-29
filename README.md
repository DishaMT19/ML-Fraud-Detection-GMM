## 📌 GMM-Based Anomaly & Fraud Detection System

This project implements a Machine Learning–based anomaly and fraud detection system using a Gaussian Mixture Model (GMM). The system detects abnormal patterns in input data and classifies them as Normal or Anomalous/Fraudulent.

A Flask web application is used to provide an interactive interface for prediction, along with trained machine learning models for preprocessing and detection.

## 🎯 Objective

The main objective of this project is to identify anomalous or potentially fraudulent data points using an unsupervised learning approach, without relying on labeled fraud data.

## 🧠 Machine Learning Approach

Gaussian Mixture Model (GMM) for anomaly detection

StandardScaler for feature normalization

Principal Component Analysis (PCA) for dimensionality reduction

Anomaly score–based decision making

This approach is well suited for real-world fraud detection scenarios where labeled data is scarce.

## ⚙️ Technologies Used

Python

Flask

Scikit-learn

NumPy

HTML / CSS

Gaussian Mixture Model (GMM)

## 📁 Project Structure
GMM-Fraud-Detection/
│
├── app.py                         # Flask backend application
├── test_api.py                    # API testing script
│
├── templates/
│   ├── index.html                 # Main web interface
│   └── result.html                # Result display page
│
├── models/
│   ├── gmm_fraud.pkl              # Trained GMM model
│   ├── scaler.pkl                 # Feature scaler
│   └── pca.pkl                    # PCA model
│
├── notebooks/
│   ├── GMM_Anomaly_Detection.ipynb
│   ├── gmm_fraud.ipynb
│   ├── Untitled.ipynb
│   ├── Untitled1.ipynb
│   └── Untitled2.ipynb
│
├── requirements.txt               # Project dependencies
└── README.md                      # Documentation

## 🚀 How to Run the Project
Step 1: Install Dependencies
pip install -r requirements.txt

Step 2: Run the Flask Application
python app.py

Step 3: Open in Browser
http://127.0.0.1:5000

Step 4: Use the Web Interface

Upload or input data (as supported)

Click Predict

View anomaly / fraud prediction and result

## 📊 Output

Classification of input as Normal or Anomalous/Fraud

Visual representation of results (palette / output page)

Model-based prediction using anomaly scores

## 🔍 Applications

Fraud detection in financial systems

Anomaly detection in transaction data

Security monitoring systems

Risk analysis applications

## 🚧 Limitations

Performance depends on data distribution

Threshold tuning affects prediction accuracy

Model may require retraining for new datasets

## 🔮 Future Enhancements

Cloud deployment

Batch prediction support

Visualization of anomaly scores

Integration with real-time data streams

## 📸 Project Demo

![Project Screenshot](screenshot.png)


## 👩‍💻 Developer

Disha Mt
