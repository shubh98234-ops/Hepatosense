from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('predictor/', views.predictor, name='predictor'),
    path('screener/', views.screener, name='screener'),  
    path('contact/', views.contact, name='contact'),
    path('search/', views.search, name='search'),
]
