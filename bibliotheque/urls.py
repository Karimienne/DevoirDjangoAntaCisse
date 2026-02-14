from django.contrib import admin
from django.urls import path
from gestion.views import *

urlpatterns = [

    path('', accueil, name='accueil'),

    path('livres/', listeLivre, name='listeLivre'),
    path('livres/add/', addLivre, name='addLivre'),
    path('livres/delete/<int:id>/', deleteLivre, name='supLivre'),
    path('livres/edit/<int:id>/', modifLivre, name='modifLivre'),
    path('livres/update/', updateLivre, name='updateLivre'),

    path('emprunts/', listeEmprunt, name='listeEmprunt'),
    path('emprunts/add/', addEmprunt, name='addEmprunt'),

    path('admin/', admin.site.urls),
]
