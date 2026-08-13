from django.contrib import admin
from django.urls import path
from messapp import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login, name="login"),
    path("register/", views.register, name="register"),
    path("student_home/", views.student_home, name="student_home"),
    path("add_menu/", views.add_menu, name="add_menu"),
    path("select_food/", views.select_food, name="select_food"),
    path("admin_login/", views.admin_login, name="admin_login"),
    path("admin_logout/", views.admin_logout, name="admin_logout"),
    path("student_logout/", views.student_logout, name="student_logout"),
    path("admin_home/", views.admin_home, name="admin_home"),
    path("mess_details/", views.mess_details, name="mess_details"),
    path("mess_filter/", views.mess_filter, name="mess_filter"),
    path("student_details/", views.student_details, name="student_details"),

]