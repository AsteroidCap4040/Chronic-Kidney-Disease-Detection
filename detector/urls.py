# from django.urls import path
# from . import views

# urlpatterns = [
#     path('predict/', views.predict_ckd, name='predict_ckd'),
#     path('result/<str:prediction>/', views.ckd_result, name='ckd_result'),
# ]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.predict_ckd, name='home'),  # root URL now points to predict_ckd
    path('predict/', views.predict_ckd, name='predict_ckd'),
    path('result/<str:prediction>/', views.ckd_result, name='ckd_result'),
]
