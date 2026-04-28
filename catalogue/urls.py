from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_films, name='liste_films'),
    path('ajouter/', views.ajouter_film, name='ajouter_film'),
    path('modifier/<int:pk>/', views.modifier_film, name='modifier_film'),
    path('supprimer/<int:pk>/', views.supprimer_film, name='supprimer_film'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
]