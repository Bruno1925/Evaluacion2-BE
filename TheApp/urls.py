from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('categoria/<int:categoria_id>/', views.categoria, name='categoria'),
    path('guitarra/<int:guitarra_id>/', views.detalle_guitarra, name='detalle_guitarra'),
    path('troleo',views.compra, name='compra')
]
