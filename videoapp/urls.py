from django.urls import path
from . import views

urlpatterns = [
    path('',views.dashboard,name='dashboard'),
    path('videocall/',views.videocall,name='videocall'),
    
    path('join_room/',views.join_room,name='join_room'),
]
