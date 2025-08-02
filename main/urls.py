from django.urls import path
from . import views

urlpatterns = [
    path('', views.base, name='home'),
    path('data', views.data, name='data'),
    path('like/<int:quote_id>/', views.like, name='like'),
    path('dislike/<int:quote_id>/', views.dislike, name='dislike')
]