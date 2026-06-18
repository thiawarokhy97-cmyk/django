from django.urls import path
from . import views


urlpatterns = [
    path('', views.login_vue, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_vue, name='login'),
    path('dashboard/', views.index, name='dashboard'),
    path('logout', views.logout_user, name='logout'),
   ]  
