from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.getEmployes, name='liste_employe'),
    path('create/', views.postEmployes, name='create_employe'),
    path('edit/<int:id>/', views.putEmployes, name='edit_employe'),
    path('delete/<int:id>/', views.deleteEmploye, name='delete_employe'),
]
