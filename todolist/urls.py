from django.urls import path
from . import views


urlpatterns = [
    path("", views.list_tache_view, name="liste_tache"),
    path("supprimer/<int:id_tache>/",views.supprimer_tache_view, name="supprimer_tache"),
    path("modifier/<int:id_tache>/", views.modifier_tache_view, name="modifier_tache"),
]
