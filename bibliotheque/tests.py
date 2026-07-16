from django.test import TestCase
from django.urls import reverse

from .models import Emprunt, Livre, Media, Membre

class MembreTest(TestCase):

    def test_creation_membre(self):
        membre = Membre.objects.create(
            nom="Jean Dupont",
            telephone="0612345678",
            email="jean@test.fr",
        )

        self.assertEqual(membre.nom, "Jean Dupont")

    def test_str_membre(self):
        membre = Membre.objects.create(
            nom="Jean Dupont",
            telephone="0612345678",
            email="jean@test.fr",
        )

        self.assertEqual(str(membre), "Jean Dupont")

    def test_liste_membres(self):
        response = self.client.get(reverse("liste_membres"))
        self.assertEqual(response.status_code, 200)

    def test_ajouter_media(self):
        response = self.client.post(
            reverse("ajouter_media"),
            {
                "type_media": "livre",
                "titre": "Le Petit Prince",
                "personne": "Antoine de Saint-Exupéry",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Livre.objects.filter(titre="Le Petit Prince").exists()
        )

    def test_creer_emprunt(self):
        membre = Membre.objects.create(
            nom="Jean Dupont",
            telephone="0612345678",
            email="jean2@test.fr",
        )

        media = Media.objects.create(
            titre="Harry Potter",
            disponible=True,
        )

        response = self.client.post(
            reverse("creer_emprunt"),
            {
                "membre": membre.id,
                "media": media.id,
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Emprunt.objects.count(), 1)
