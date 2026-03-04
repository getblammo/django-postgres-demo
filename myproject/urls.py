"""
URL configuration for myproject.
"""

from django.contrib import admin
from django.urls import path

from myproject.views import dashboard_view, home, login_view, logout_view, signup_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("signup/", signup_view, name="signup"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("dashboard/", dashboard_view, name="dashboard"),
]
