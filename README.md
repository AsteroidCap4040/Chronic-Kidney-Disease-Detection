# 🩺 CKD Detection Website (Django + Machine Learning)

This project is a Chronic Kidney Disease (CKD) Detection Web Application developed using **Django** as the backend framework and a robust **machine learning ensemble model** trained on patient medical data. The application allows users (or medical professionals) to input various health indicators and receive a prediction on whether a patient is likely to have CKD.

---

## 🚀 Features

- ✅ Web-based CKD detection interface using Django
- ✅ User-friendly form to collect:
  - General patient information
  - Urine test results
  - Blood test indicators
- ✅ Backend powered by **ensemble of top-performing ML models**
- ✅ Predictive system outputs **CKD or Not CKD**
- ✅ Pickle-based API integration of ML model
- ✅ Clean and minimalistic GUI for ease of use

---

## 🧠 Machine Learning Models Used

The system evaluates multiple classification models:

- Decision Tree Classifier
- Random Forest Classifier
- Naive Bayes Classifier
- Support Vector Machine (SVM)
- K-Nearest Neighbors (KNN)
- XGBoost Classifier

### ✅ Ensemble Strategy:
The best-performing models were selected and **combined into an ensemble** to enhance prediction accuracy:
- XGBoost
- Naive Bayes
- Random Forest
- Decision Tree

This ensemble was trained, tested, and serialized into a `pkl` file using `joblib`/`pickle` and integrated into the Django backend for predictions.

---

## 🛠️ Technologies Used

- **Frontend**: HTML, CSS (basic styling), Django Templates
- **Backend**: Python, Django
- **Machine Learning**: Scikit-learn, XGBoost, Pandas, NumPy
- **Model Deployment**: Pickle/Joblib API integration
- **IDE**: VS Code
---

## 🧪 Input Features

The system collects features like:

- Age, Blood Pressure, Specific Gravity, Albumin
- Sugar, Red Blood Cells, Pus Cell, Pus Cell Clumps
- Bacteria, Blood Glucose Random, Blood Urea, Serum Creatinine
- Sodium, Potassium, Hemoglobin, Packed Cell Volume
- White Blood Cell Count, Red Blood Cell Count
- Hypertension, Diabetes Mellitus, Coronary Artery Disease
- Appetite, Pedal Edema, Anemia

*(Exact fields depend on your form setup)*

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
## Screenshots
<img width="1920" height="2436" alt="Screenshot 2025-08-03 at 00-03-09 CKD Detection" src="https://github.com/user-attachments/assets/d5d3abc6-b39b-4b1f-91de-8a1a81415edc" />
<img width="1920" height="880" alt="Screenshot 2025-08-03 at 00-02-55 CKD Detection Result" src="https://github.com/user-attachments/assets/dfb52439-0fea-4ac0-ae4d-799570180bbb" />
