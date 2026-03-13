# from allauth.account.views import LoginView
from django.urls import path
from . import views

urlpatterns = [
   path('login', views.login, name='login'),
   # path('login/', LoginView.as_view(), name='login'),
   path('register', views.register, name='register'),
   path('logout', views.logout, name='logout'),
   path('dashboard', views.dashboard, name='dashboard'),
]