from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from gestion.models import Livre, Emprun
from django.db.models import Count


# ==========================
# PAGE INDEX SIMPLE
# ==========================

def index(request):
    return HttpResponse("<h1 style='color:green;text-align:center'>WELCOME TO BIBLIOTHEQUE</h1>")


# ==========================
# ACCUEIL (STATISTIQUES)
# ==========================

def accueil(request):

    livres = Livre.objects.all()

    # Nombre de livres disponibles
    nb_dispo = 0
    for livre in livres:
        emprunt_actif = Emprun.objects.filter(
            livre=livre,
            dateRetour__isnull=True
        ).exists()

        if not emprunt_actif:
            nb_dispo += 1

    # Livre le plus emprunté
    livre_plus = Livre.objects.annotate(
        total=Count('emprun')
    ).order_by('-total').first()

    return render(request, 'gestion/accueil.html', {
        'livres': livres,
        'nb_dispo': nb_dispo,
        'livre_plus': livre_plus
    })


# ==========================
# CRUD LIVRE
# ==========================

def listeLivre(request):
    livres = Livre.objects.all()
    return render(request, 'gestion/listeLivre.html', {'livres': livres})


def addLivre(request):
    if request.method == 'POST':
        titre = request.POST['titre']
        auteur = request.POST['auteur']
        isbn = request.POST['isbn']

        Livre.objects.create(
            titre=titre,
            auteur=auteur,
            isbn=isbn
        )

        return redirect("listeLivre")

    return render(request, 'gestion/addLivre.html')


def deleteLivre(request, id):
    livre = get_object_or_404(Livre, id=id)
    livre.delete()
    return redirect("listeLivre")


def modifLivre(request, id):
    livre = get_object_or_404(Livre, id=id)
    return render(request, 'gestion/updateLivre.html', {'livre': livre})


def updateLivre(request):
    if request.method == 'POST':
        livre = get_object_or_404(Livre, id=request.POST['id'])
        livre.titre = request.POST['titre']
        livre.auteur = request.POST['auteur']
        livre.isbn = request.POST['isbn']
        livre.save()

    return redirect("listeLivre")


# ==========================
# CRUD EMPRUNT
# ==========================

def listeEmprunt(request):
    emprunts = Emprun.objects.all()
    return render(request, 'gestion/listeEmprunt.html', {'emprunts': emprunts})

def addEmprunt(request):
    livres = Livre.objects.all()

    if request.method == 'POST':
        livre_id = request.POST.get('livre')

        if livre_id:   # sécurité
            livre = get_object_or_404(Livre, id=livre_id)
            Emprun.objects.create(livre=livre)
            return redirect('listeEmprunt')

    return render(request, 'gestion/addEmprunt.html', {'livres': livres})

