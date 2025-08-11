# shop/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("place-order/", views.place_order, name="place_order"),
    path("contact/", views.contact_view, name="contact"),
     path("contact/model/", views.contact_view, name="contact_model"),
     path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="/"), name="logout"),
]
