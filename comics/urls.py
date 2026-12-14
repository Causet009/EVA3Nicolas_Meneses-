from django.urls import path

from . import views


urlpatterns = [
    path('', views.catalogo, name='catalogo'),

    path(
        'comic/<int:comic_id>/',
        views.detalle_comic,
        name='detalle_comic'
    ),

    path(
        'comprobante/<str:codigo>/',
        views.comprobante,
        name='comprobante'
    ),

    path(
        'registro/',
        views.registro,
        name='registro'
    ),
]