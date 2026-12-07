from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('start/<int:transport_id>/', views.start_rent, name='start_rent'),
    path('finish/<int:session_id>/', views.finish_rent, name='finish_rent'),
]
