from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_view, name='list_view'),
    path('create/', views.create_view, name='create_view'),
    path('update/<int:id>/', views.update_view, name='update_view'),
    path('delete/<int:id>/', views.delete_view, name='delete_view'),  
    path('hello/', views.hello_world, name='hello_world'),
]