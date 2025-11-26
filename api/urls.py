from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter



router = DefaultRouter()
router.register(r'doctor', views.DoctorViewSet, basename='doctor')
router.register(r'madre', views.MadreViewSet, basename='madre')
router.register(r'partos', views.PartoViewSet, basename='parto')
router.register(r'recien_nacidos', views.RecienNacidoViewSet, basename='recien_nacido')


urlpatterns =  [
    path('', include(router.urls)),
    path('estadisticas/partos/', views.estadisticas_partos, name='estadisticas_partos'),
    path('estadisticas/nacidos/', views.estadisticas_nacidos, name='estadisticas_nacidos'),
    path('estadisticas/madres/', views.estadisticas_madres, name='estadisticas_madres'),
]