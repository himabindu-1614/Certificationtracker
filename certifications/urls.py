from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('verify/<int:pk>/', views.verify_certificate, name='verify_certificate'),

    path('upload/', views.upload_certificate, name='upload'),
    path('edit/<int:pk>/', views.edit_certificate, name='edit_certificate'),
    path('delete/<int:pk>/', views.delete_certificate, name='delete_certificate'),
]