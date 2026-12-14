from django.urls import path
from django.contrib.auth import views as auth_views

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

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='comics/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'mis-reservas/',
        views.mis_reservas,
        name='mis_reservas'
    ),
]