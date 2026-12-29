from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('whitelist/agregar/', views.agregar_jugador, name='agregar_jugador'),
    path('whitelist/eliminar/<str:nombre>/', views.eliminar_jugador, name='eliminar_jugador'),
    path('login/', auth_views.LoginView.as_view(template_name='panel/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
