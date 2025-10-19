from django.urls import path
from . import views

app_name = 'hello'

urlpatterns = [
    path('', views.hello_view, name='hello'),
    path('template/', views.hello_template_view, name='hello_template'),
]