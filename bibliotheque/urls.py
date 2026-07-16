from django.urls import path

from . import views

urlpatterns = [
    path("membres/", views.liste_membres, name="liste_membres"),
    path("membres/creer/", views.creer_membre, name="creer_membre"),
    path("membres/modifier/<int:membre_id>/", views.modifier_membre, name="modifier_membre"),
    path("membres/supprimer/<int:membre_id>/", views.supprimer_membre, name="supprimer_membre"),

    path("medias/", views.liste_medias, name="liste_medias"),
    path("medias/ajouter/", views.ajouter_media, name="ajouter_media"),

    path("emprunts/", views.liste_emprunts, name="liste_emprunts"),
    path("emprunts/creer/", views.creer_emprunt, name="creer_emprunt"),
    path("emprunts/retour/<int:emprunt_id>/", views.retourner_emprunt, name="retourner_emprunt"),
]