from django.urls import path
from .views import post_to_instagram, list_data, Home
urlpatterns = [
    path("", Home, name="home"),
    path("post/", post_to_instagram, name="post_to_instagram"),
    path("data/", list_data, name="list_data"),
]