import logging

from datetime import timedelta

from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import CD, DVD, Emprunt, Livre, Media, Membre

logger = logging.getLogger(__name__)


def liste_membres(request):
    membres = Membre.objects.all()
    return render(
        request,
        "bibliotheque/liste_membres.html",
        {"membres": membres},
    )


def creer_membre(request):
    if request.method == "POST":
        Membre.objects.create(
            nom=request.POST["nom"],
            telephone=request.POST["telephone"],
            email=request.POST["email"],
        )
        logger.info("Un membre a été créé.")
        return redirect("liste_membres")

    return render(request, "bibliotheque/creer_membre.html")


def modifier_membre(request, membre_id):
    membre = get_object_or_404(Membre, id=membre_id)

    if request.method == "POST":
        membre.nom = request.POST["nom"]
        membre.telephone = request.POST["telephone"]
        membre.email = request.POST["email"]
        membre.save()
        logger.info("Un membre a été modifié.")
        return redirect("liste_membres")

    return render(
        request,
        "bibliotheque/modifier_membre.html",
        {"membre": membre},
    )


def supprimer_membre(request, membre_id):
    membre = get_object_or_404(Membre, id=membre_id)

    if request.method == "POST":
        membre.delete()
        logger.info("Un membre a été supprimé.")
        return redirect("liste_membres")

    return render(
        request,
        "bibliotheque/supprimer_membre.html",
        {"membre": membre},
    )


def liste_medias(request):
    medias = Media.objects.all()
    return render(
        request,
        "bibliotheque/liste_medias.html",
        {"medias": medias},
    )


def ajouter_media(request):
    message = None

    if request.method == "POST":
        type_media = request.POST["type_media"]
        titre = request.POST["titre"]
        personne = request.POST["personne"]

        if type_media == "livre":
            Livre.objects.create(titre=titre, auteur=personne)
        elif type_media == "cd":
            CD.objects.create(titre=titre, artiste=personne)
        elif type_media == "dvd":
            DVD.objects.create(titre=titre, realisateur=personne)
        else:
            message = "Type de média incorrect."

        if message is None:
            logger.info("Un média a été ajouté.")
            return redirect("liste_medias")

    return render(
        request,
        "bibliotheque/ajouter_media.html",
        {"message": message},
    )


def creer_emprunt(request):
    message = None
    membres = Membre.objects.all()
    medias = Media.objects.filter(disponible=True)

    if request.method == "POST":
        membre = get_object_or_404(Membre, id=request.POST["membre"])
        media = get_object_or_404(Media, id=request.POST["media"])

        emprunts_en_cours = Emprunt.objects.filter(
            membre=membre,
            date_retour_effective__isnull=True,
        )

        retard = emprunts_en_cours.filter(
            date_retour_prevue__lt=timezone.localdate(),
        ).exists()

        if retard:
            message = "Ce membre a un emprunt en retard."
        elif emprunts_en_cours.count() >= 3:
            message = "Ce membre a déjà 3 emprunts."
        elif not media.disponible:
            message = "Ce média n'est pas disponible."
        else:
            Emprunt.objects.create(
                membre=membre,
                media=media,
                date_emprunt=timezone.localdate(),
                date_retour_prevue=timezone.localdate()
                + timedelta(days=7),
            )

            logger.info("Un emprunt a été créé.")
            media.disponible = False
            media.save()

            return redirect("liste_medias")

    return render(
        request,
        "bibliotheque/creer_emprunt.html",
        {
            "membres": membres,
            "medias": medias,
            "message": message,
        },
    )



def liste_emprunts(request):
    emprunts = Emprunt.objects.filter(
        date_retour_effective__isnull=True
    )

    return render(
        request,
        "bibliotheque/liste_emprunts.html",
        {"emprunts": emprunts},
    )



def retourner_emprunt(request, emprunt_id):
    emprunt = get_object_or_404(Emprunt, id=emprunt_id)

    if request.method == "POST":
        emprunt.date_retour_effective = timezone.localdate()
        emprunt.save()

        emprunt.media.disponible = True
        emprunt.media.save()

        logger.info("Un emprunt a été retourné.")
        return redirect("liste_medias")

    return render(
        request,
        "bibliotheque/retourner_emprunt.html",
        {"emprunt": emprunt},
    )