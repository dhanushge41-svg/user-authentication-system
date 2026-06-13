from django.urls import path
from .views import *
urlpatterns = [
    path('home',home,name='home'),
    path('add/',add,name='add'),
    path('hdelete/<int:pk>',hdelete,name='hdelete'),
    path('trash/',trash,name='trash')

]