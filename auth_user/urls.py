from django.urls import path
from .views import *


urlpatterns=[
    path('',login_,name='login_'),
    path('register',register,name='register'),
    path('logout/',logout_,name='logout_'),
    path('profile/',profile_,name='profile_'),
    path('update/',update,name='update'),
    path('reset_psw/',reset_pasw,name='reset_pasw'),
    path('forget/',forget,name='forget'),
    path('pimage/',update_image,name="update_image")
]