from django.urls import path
from .views import listView, createView, deleteView, detailView


urlpatterns = [
    path('', listView, name='list'),
    path('create/', createView, name='create'),
    path('delete/<int:id>/', deleteView, name='delete'),
    path('detail/<int:id>/', detailView, name='detail'),
]
