from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path("register",views.regist),
    path("login",views.login),
    path("home",views.home),
    path("forget",views.forget),
    path("reset",views.reset),
    path("logout",views.logout,name="logout"),
    path("",views.web),
    path("my",views.mypage),
    path("otp",views.otp),
    path("userdet",views.usersdetails,name="usersdetails"),
    path("profile",views.profile),
    path("delete",views.delete)
    
]