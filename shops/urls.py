from django.urls import path
from . import views

urlpatterns = [
    path('', views.ration_shops, name='shops_list'),
]
