from django.urls import path
from Hope101 import views

urlpatterns = [
    path('', views.home, name='index'),
    path('about/', views.about, name='aboutus'),
    path('contact/', views.contact, name='contactus'),
]

