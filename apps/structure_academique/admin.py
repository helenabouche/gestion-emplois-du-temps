from django.contrib import admin
from .models import (
    AnneeAcademique,
    Semestre,
    Cycle,
    Niveau,
    Departement,
    Filiere,
    Groupe,
    Creneau,
)


@admin.register(AnneeAcademique)
class AnneeAcademiqueAdmin(admin.ModelAdmin):
    list_display = ("libelle", "date_debut", "date_fin", "statut")
    list_filter = ("statut",)
    search_fields = ("libelle",)


@admin.register(Semestre)
class SemestreAdmin(admin.ModelAdmin):
    list_display = (
        "code", "libelle", "annee_academique",
        "date_debut", "date_fin", "actif"
    )
    list_filter = ("annee_academique", "actif")
    search_fields = ("code", "libelle")


@admin.register(Cycle)
class CycleAdmin(admin.ModelAdmin):
    list_display = ("code", "libelle", "actif")
    list_filter = ("actif",)
    search_fields = ("code", "libelle")


@admin.register(Niveau)
class NiveauAdmin(admin.ModelAdmin):
    list_display = ("code", "libelle", "cycle", "ordre")
    list_filter = ("cycle",)
    search_fields = ("code", "libelle")


@admin.register(Departement)
class DepartementAdmin(admin.ModelAdmin):
    list_display = ("code", "nom", "actif")
    list_filter = ("actif",)
    search_fields = ("code", "nom")


@admin.register(Filiere)
class FiliereAdmin(admin.ModelAdmin):
    list_display = ("code", "nom", "departement", "cycle", "actif")
    list_filter = ("departement", "cycle", "actif")
    search_fields = ("code", "nom")


@admin.register(Groupe)
class GroupeAdmin(admin.ModelAdmin):
    list_display = (
        "code", "nom", "filiere", "niveau",
        "annee_academique", "effectif", "actif"
    )
    list_filter = ("filiere", "niveau", "annee_academique", "actif")
    search_fields = ("code", "nom")


@admin.register(Creneau)
class CreneauAdmin(admin.ModelAdmin):
    list_display = ("jour", "heure_debut", "heure_fin", "actif")
    list_filter = ("jour", "actif")
    ordering = ("jour", "heure_debut")