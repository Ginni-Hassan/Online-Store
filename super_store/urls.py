from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from storefront import views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("store/", views.store, name="store"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
