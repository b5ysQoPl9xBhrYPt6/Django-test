from django.urls import path
from home_app import views

urlpatterns = [
    path('', views.render_home, name='home')
]
