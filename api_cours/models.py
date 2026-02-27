from django.db import models

class Cours(models.Model):
    titre = models.CharField(max_length=200)
    nom_programmation = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.titre