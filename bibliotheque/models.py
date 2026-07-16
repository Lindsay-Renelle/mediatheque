from datetime import timedelta

from django.db import models
from django.utils import timezone


def date_retour_dans_une_semaine():
    return timezone.localdate() + timedelta(days=7)


class Membre(models.Model):
    nom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nom


class Media(models.Model):
    titre = models.CharField(max_length=150)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titre


class Livre(Media):
    auteur = models.CharField(max_length=150)


class CD(Media):
    artiste = models.CharField(max_length=150)


class DVD(Media):
    realisateur = models.CharField(max_length=150)


class JeuDePlateau(models.Model):
    nom = models.CharField(max_length=150)
    createur = models.CharField(max_length=150)

    def __str__(self):
        return self.nom


class Emprunt(models.Model):
    membre = models.ForeignKey(
        Membre,
        on_delete=models.CASCADE,
        related_name="emprunts",
    )
    media = models.ForeignKey(
        Media,
        on_delete=models.CASCADE,
        related_name="emprunts",
    )
    date_emprunt = models.DateField(default=timezone.localdate)
    date_retour_prevue = models.DateField(
        default=date_retour_dans_une_semaine
    )
    date_retour_effective = models.DateField(
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.membre} - {self.media}"

    def est_en_retard(self):
        return (
            self.date_retour_effective is None
            and self.date_retour_prevue < timezone.localdate()
        )