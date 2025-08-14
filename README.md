# Real-Time Face Recognition System

This project is a real-time face recognition system built in Python. It uses a live webcam feed to detect and identify individuals by comparing their facial features against a database of known people. The system is designed for applications such as personal computer access or online meeting authentication.

## Description

This application leverages computer vision and machine learning to provide a robust solution for real-time identity verification. The system captures video frames via OpenCV, processes them using the `face_recognition` (dlib) library to locate and encode facial features, and then compares these encodings against a database of known individuals stored in MongoDB. The project also integrates Azure's Face API for enhanced, cloud-based recognition capabilities and places a strong emphasis on ethical AI practices.

## Key Features

- **Live Video Processing:** Captures and processes a real-time video stream from a webcam using OpenCV.
- **Accurate Face Detection:** Utilizes the highly accurate `face_recognition` (dlib) library to locate and isolate faces within video frames.
- **Facial Encoding:** Creates a unique 128-point facial encoding for each detected face to serve as a digital signature.
- **Cloud Integration:** Enhances recognition capabilities by integrating with **Microsoft Azure's Cognitive Services (Face API)**.
- **Database Integration:** Stores and retrieves facial encodings and identities from a **MongoDB** database for real-time comparison.
- **Ethical AI Practices:** Implements data anonymization and user consent protocols to ensure user privacy and data integrity.

## Technologies Used

- **Core:** Python, OpenCV, face_recognition (dlib)
- **Database:** MongoDB
- **Cloud Services:** Microsoft Azure Face API
