# import joblib
# import os
# from django.conf import settings

# model_path = os.path.join(settings.BASE_DIR, 'model/voting_classifier_model.pkl')
# model = joblib.load(model_path)


# from django.shortcuts import render
# from .forms import CKDForm

# def predict_ckd(request):
#     prediction = None
#     if request.method == 'POST':
#         form = CKDForm(request.POST)
#         if form.is_valid():
#             input_data = list(form.cleaned_data.values())
#             # Encode categorical variables if needed
#             input_data = preprocess_input(input_data)
#             prediction = model.predict([input_data])[0]
#     else:
#         form = CKDForm()
#     return render(request, 'detector/predict.html', {'form': form, 'prediction': prediction})

# def preprocess_input(data):
#     # Convert categorical variables to numeric values here
#     mapping = {
#         'normal': 1, 'abnormal': 0,
#         'present': 1, 'notpresent': 0,
#         'yes': 1, 'no': 0,
#         'good': 1, 'poor': 0
#     }
#     return [mapping.get(item, item) for item in data]


from django.shortcuts import render, redirect
from .forms import CKDForm
import joblib
import os
from django.conf import settings

model_path = os.path.join(settings.BASE_DIR, 'model/voting_classifier_model.pkl')
model = joblib.load(model_path)

def predict_ckd(request):
    if request.method == 'POST':
        form = CKDForm(request.POST)
        if form.is_valid():
            input_data = list(form.cleaned_data.values())
            input_data = preprocess_input(input_data)
            prediction = model.predict([input_data])[0]
            # Redirect to result page with prediction
            return redirect('ckd_result', prediction=prediction)
    else:
        form = CKDForm()
    return render(request, 'detector/predict.html', {'form': form})

def ckd_result(request, prediction):
    if prediction == '1.0' or prediction == '1':
        message = "CKD detected. Please consult a doctor."
    else:
        message = "No CKD detected. You are healthy."
    return render(request, 'detector/result.html', {'message': message})


def preprocess_input(data):
    mapping = {
        'normal': 1, 'abnormal': 0,
        'present': 1, 'notpresent': 0,
        'yes': 1, 'no': 0,
        'good': 1, 'poor': 0
    }
    return [mapping.get(item, item) for item in data]
