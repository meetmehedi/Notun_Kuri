from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("page/", views.web_page, name="web_page"),
    path("public/", views.public_view, name="public_view"),
    path("portal/", views.portal_view, name="portal_view"),
    path("login/", views.login_view, name="login_view"),
]
