from django.urls import path
from . import views


urlpatterns = [

    # Home → Login Page
    path('', views.user_login, name='home'),

    path('register/', views.register, name='register'),

    path('login/', views.user_login, name='login'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('logout/', views.user_logout, name='logout'),

    path('courseform/', views.course_form, name='courseform'),
    path('send-email/', views.send_email_view, name='send_email'),

]
