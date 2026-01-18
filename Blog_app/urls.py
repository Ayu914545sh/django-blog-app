from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.create_post, name='create_post'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('edit/<int:id>/', views.edit_post, name='edit_post'),
    path('delete/<int:id>/', views.delete_post, name='delete_post'),
    path('register/', views.register, name='register'),
    path('subscription/', views.subscription, name='subscription'),
    path('payment/<int:amount>/', views.payment, name='payment'),
    path('success/', views.send_mail_view, name='success'),
]
