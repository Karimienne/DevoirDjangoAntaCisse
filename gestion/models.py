from django.db import models

# Create your models here.

from django.db import models


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)

    def __str__(self):
        return self.titre

class Emprun(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE)
    dateEmprun = models.DateField(auto_now_add=True)
    dateRetour = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.livre.titre} - {self.dateEmprun}"
