# forms.py
from django import forms

class CKDForm(forms.Form):
    age = forms.FloatField(label="Age (years)", widget=forms.NumberInput(attrs={'placeholder': 'Enter age'}))
    bp = forms.FloatField(label="Blood Pressure (mm/Hg)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 70'}))
    sg = forms.FloatField(label="Specific Gravity", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 1.020'}))
    al = forms.FloatField(label="Albumin", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 1'}))
    su = forms.FloatField(label="Sugar", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 0'}))
    
    rbc = forms.ChoiceField(label="Red Blood Cells", choices=[('normal', 'Normal'), ('abnormal', 'Abnormal')])
    pc = forms.ChoiceField(label="Pus Cell", choices=[('normal', 'Normal'), ('abnormal', 'Abnormal')])
    pcc = forms.ChoiceField(label="Pus Cell Clumps", choices=[('present', 'Present'), ('notpresent', 'Not Present')])
    ba = forms.ChoiceField(label="Bacteria", choices=[('present', 'Present'), ('notpresent', 'Not Present')])
    
    bgr = forms.FloatField(label="Blood Glucose Random (mg/dl)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 121'}))
    bu = forms.FloatField(label="Blood Urea (mg/dl)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 36'}))
    sc = forms.FloatField(label="Serum Creatinine (mg/dl)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 1.2'}))
    sod = forms.FloatField(label="Sodium (mEq/L)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 138'}))
    pot = forms.FloatField(label="Potassium (mEq/L)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 4.5'}))
    hemo = forms.FloatField(label="Hemoglobin (g/dl)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 15'}))
    
    pcv = forms.FloatField(label="Packed Cell Volume", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 44'}))
    wc = forms.FloatField(label="White Blood Cell Count (cells/cumm)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 7800'}))
    rc = forms.FloatField(label="Red Blood Cell Count (millions/cumm)", widget=forms.NumberInput(attrs={'placeholder': 'e.g. 5.2'}))
    
    htn = forms.ChoiceField(label="Hypertension", choices=[('yes', 'Yes'), ('no', 'No')])
    dm = forms.ChoiceField(label="Diabetes Mellitus", choices=[('yes', 'Yes'), ('no', 'No')])
    cad = forms.ChoiceField(label="Coronary Artery Disease", choices=[('yes', 'Yes'), ('no', 'No')])
    appet = forms.ChoiceField(label="Appetite", choices=[('good', 'Good'), ('poor', 'Poor')])
    pe = forms.ChoiceField(label="Pedal Edema", choices=[('yes', 'Yes'), ('no', 'No')])
    ane = forms.ChoiceField(label="Anemia", choices=[('yes', 'Yes'), ('no', 'No')])
