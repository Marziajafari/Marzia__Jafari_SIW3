from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:id>/', views.course_detail, name='course_detail'),
    path('courses/<int:id>/edit/', views.edit_course, name='edit_course'),
    path('courses/<int:id>/delete/', views.delete_course, name='delete_course'),
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('create/', views.create_course, name='create_course'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]
