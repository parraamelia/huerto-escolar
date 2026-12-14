
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('cultivos/', views.lista_cultivos, name='lista_cultivos'),
    path('cultivos/crear/', views.crear_cultivo, name='crear_cultivo'),
    path('cultivos/<int:pk>/', views.detalle_cultivo, name='detalle_cultivo'),
]
