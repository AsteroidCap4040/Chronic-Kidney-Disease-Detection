# 🩺 CKD Detection Website (Django + Machine Learning)

This is a web-based Chronic Kidney Disease (CKD) Detection system developed using **Django** and an **ensemble of machine learning models**. It allows users (e.g., doctors or medical staff) to input patient data and receive instant predictions on whether the patient is likely to have CKD.

---

## 🚀 Features

- ✅ Web-based CKD detection built with Django
- ✅ Simple and intuitive UI for data input
  - General info
  - Urine test details
  - Blood test indicators
- ✅ Ensemble model combining the best-performing classifiers
- ✅ Model serialized using `pickle` and used as an API
- ✅ Real-time CKD prediction: **CKD** / **Not CKD**
- ✅ Render-compatible for cloud deployment

---

## 🧠 Machine Learning Pipeline

The system uses and evaluates the following models:

- Decision Tree Classifier
- Random Forest Classifier
- Naive Bayes Classifier
- Support Vector Machine (SVM)
- K-Nearest Neighbors (KNN)
- XGBoost Classifier

### ✅ Final Ensemble:
The top models were selected and combined for optimal performance:

- ✔️ XGBoost  
- ✔️ Naive Bayes  
- ✔️ Random Forest  
- ✔️ Decision Tree

These models were trained and ensembled. The final model was exported as a `.pkl` file and integrated into the Django backend.

Git Repository (Trained Models) - https://github.com/AsteroidCap4040/CKD_Models/tree/main/CKD_new

---

## 🛠️ Tech Stack

| Layer        | Technologies                                      |
|--------------|---------------------------------------------------|
| Frontend     | HTML, CSS, Django Templates                       |
| Backend      | Django, Python                                    |
| ML Libraries | Scikit-learn, XGBoost, Pandas, NumPy              |
| Deployment   | Render, Gunicorn, Pickle, SQLite (default DB)     |
| Dev Tools    | VS Code                                           |

---

## 🧪 Input Fields

The application collects comprehensive medical attributes, including:

- **General Info**: Age, Blood Pressure
- **Urine Analysis**: Specific Gravity, Albumin, Sugar, Red/White Blood Cells, Pus Cell Clumps, Bacteria
- **Blood Tests**: Blood Glucose Random, Blood Urea, Serum Creatinine, Hemoglobin, Packed Cell Volume, WBC Count, RBC Count
- **Other**: Hypertension, Diabetes Mellitus, Coronary Artery Disease, Appetite, Pedal Edema, Anemia

---

## 📦 How to Run Locally

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/ckd-detection-django.git
   cd ckd-detection-django

2. **Download Requirements**
   ```bash
   pip install -r requirements.txt
   
3. **Run the Django App**
   ```bash
   python manage.py migrate
   python manage.py runserver

---
## 🚀 How to Deploy on Render

Render is a cloud platform that allows easy deployment of web apps, including Django projects.

### 1. **Setup the Render Environment**

- Go to [https://render.com](https://render.com) and **sign up** or **log in**.
- Click on **"New Web Service"**.
- Connect your **GitHub/GitLab repository** that contains this project.
- Fill in the deployment settings:

  **Basic Settings**:
  - **Name**: `ckd-detection`
  - **Environment**: `Python`
  - **Build Command**:
    ```
    pip install -r requirements.txt
    ```
  - **Start Command**:
    ```
    gunicorn ckd_detection_system.wsgi
    ```
### 2. Start Deployment & Wait for session to go live ✅✅✅
---
## Screenshots
<img width="1920" height="2436" alt="Screenshot 2025-08-03 at 00-03-09 CKD Detection" src="https://github.com/user-attachments/assets/d5d3abc6-b39b-4b1f-91de-8a1a81415edc" />
<img width="1920" height="880" alt="Screenshot 2025-08-03 at 00-02-55 CKD Detection Result" src="https://github.com/user-attachments/assets/dfb52439-0fea-4ac0-ae4d-799570180bbb" />




