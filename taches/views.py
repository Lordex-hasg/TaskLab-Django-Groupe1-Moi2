"""Vues CRUD de l'application taches (TaskLab Django — Groupe 1).

Chaque vue correspond à une URL nommée dans taches/urls.py :
liste_taches, creer_tache, modifier_tache et supprimer_tache.
"""
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TacheForm
from .models import Tache

# Codes de statut acceptés par le filtre ?statut= (A_FAIRE, EN_COURS, TERMINEE)
STATUTS_VALIDES = [code for code, _ in Tache.STATUTS]


def liste_taches(request):
    """Affiche les tâches, de la plus récente à la plus ancienne.

    Filtre optionnel par statut (variante Groupe 1) :
    ?statut=A_FAIRE, ?statut=EN_COURS ou ?statut=TERMINEE.
    Si le paramètre est absent ou invalide, toutes les tâches sont affichées.

    Template : taches/liste.html
    Contexte : taches, statut_actif ("" si aucun filtre), statuts (Tache.STATUTS)
    """
    taches = Tache.objects.all().order_by("-date_creation")
    statut = request.GET.get("statut", "").strip()
    if statut in STATUTS_VALIDES:
        taches = taches.filter(statut=statut)
    else:
        statut = ""
    contexte = {
        "taches": taches,
        "statut_actif": statut,
        "statuts": Tache.STATUTS,
    }
    return render(request, "taches/liste.html", contexte)


def creer_tache(request):
    """Crée une nouvelle tâche.

    GET  : affiche le formulaire vide.
    POST : valide le formulaire ; si valide, enregistre la tâche et
           redirige (HTTP 302) vers liste_taches, sinon réaffiche les erreurs.
    Template : taches/form.html
    Contexte : form (TacheForm), titre (titre de la page)
    """
    form = TacheForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("liste_taches")
    contexte = {"form": form, "titre": "Nouvelle tâche"}
    return render(request, "taches/form.html", contexte)


def modifier_tache(request, pk):
    """Modifie la tâche d'identifiant pk (HTTP 404 si elle n'existe pas).

    GET  : affiche le formulaire prérempli.
    POST : valide ; si valide, enregistre et redirige vers liste_taches.
    Template : taches/form.html
    Contexte : form (TacheForm lié à la tâche), titre (titre de la page)
    """
    tache = get_object_or_404(Tache, pk=pk)
    form = TacheForm(request.POST or None, instance=tache)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("liste_taches")
    contexte = {"form": form, "titre": "Modifier la tâche"}
    return render(request, "taches/form.html", contexte)


@require_POST
def supprimer_tache(request, pk):
    """Supprime la tâche d'identifiant pk puis redirige vers liste_taches.

    Accepte uniquement POST (@require_POST) : un GET renvoie HTTP 405,
    ce qui évite qu'un simple lien supprime une tâche.
    """
    tache = get_object_or_404(Tache, pk=pk)
    tache.delete()
    return redirect("liste_taches")
