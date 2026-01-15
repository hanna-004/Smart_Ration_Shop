from django.urls import path
from .views import distribute_ration, ration_history

urlpatterns = [
    path("distribute/", distribute_ration, name="distribute_ration"),
    path("history/", ration_history, name="ration_history"),

]
