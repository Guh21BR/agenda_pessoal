from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina),
    path("api/compromissos/", views.compromissos),
    path("api/compromissos/<int:id>/", views.compromisso_detalhe),
]