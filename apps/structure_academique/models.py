from django.db import models
from django.core.exceptions import ValidationError


class AnneeAcademique(models.Model):
    STATUTS = [
        ("a_venir", "À venir"),
        ("en_cours", "En cours"),
        ("terminee", "Terminée"),
    ]

    libelle = models.CharField(max_length=20, unique=True)
    date_debut = models.DateField()
    date_fin = models.DateField()
    statut = models.CharField(
        max_length=20,
        choices=STATUTS,
        default="a_venir"
    )
    description = models.TextField(blank=True)

    class Meta:
        db_table = "annee_academique"
        ordering = ["-date_debut"]
        verbose_name = "Année académique"
        verbose_name_plural = "Années académiques"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(date_fin__gt=models.F("date_debut")),
                name="annee_dates_valides"
            )
        ]

    def __str__(self):
        return self.libelle


class Semestre(models.Model):
    code = models.CharField(max_length=10)
    libelle = models.CharField(max_length=50)
    annee_academique = models.ForeignKey(
        AnneeAcademique,
        on_delete=models.PROTECT,
        related_name="semestres"
    )
    date_debut = models.DateField()
    date_fin = models.DateField()
    actif = models.BooleanField(default=True)

    class Meta:
        db_table = "semestre"
        ordering = ["annee_academique", "code"]
        constraints = [
            models.UniqueConstraint(
                fields=["annee_academique", "code"],
                name="unique_semestre_annee"
            ),
            models.CheckConstraint(
                condition=models.Q(date_fin__gt=models.F("date_debut")),
                name="semestre_dates_valides"
            )
        ]

    def __str__(self):
        return f"{self.libelle} - {self.annee_academique}"


class Cycle(models.Model):
    code = models.CharField(max_length=10, unique=True)
    libelle = models.CharField(max_length=50)
    actif = models.BooleanField(default=True)

    class Meta:
        db_table = "cycle"
        ordering = ["libelle"]

    def __str__(self):
        return self.libelle


class Niveau(models.Model):
    code = models.CharField(max_length=10, unique=True)
    libelle = models.CharField(max_length=50)
    cycle = models.ForeignKey(
        Cycle,
        on_delete=models.PROTECT,
        related_name="niveaux"
    )
    ordre = models.PositiveSmallIntegerField()

    class Meta:
        db_table = "niveau"
        ordering = ["cycle", "ordre"]
verbose_name = "Niveau"
verbose_name_plural = "Niveaux"
        constraints = [
            models.UniqueConstraint(
                fields=["cycle", "ordre"],
                name="unique_ordre_niveau_cycle"
            )
        ]

    def __str__(self):
        return f"{self.cycle} - {self.libelle}"


class Departement(models.Model):
    code = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=150, unique=True)
    actif = models.BooleanField(default=True)

    class Meta:
        db_table = "departement"
        ordering = ["nom"]
        verbose_name = "Département"
        verbose_name_plural = "Départements"

    def __str__(self):
        return self.nom


class Filiere(models.Model):
    code = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=150)
    departement = models.ForeignKey(
        Departement,
        on_delete=models.PROTECT,
        related_name="filieres"
    )
    cycle = models.ForeignKey(
        Cycle,
        on_delete=models.PROTECT,
        related_name="filieres"
    )
    actif = models.BooleanField(default=True)

    class Meta:
        db_table = "filiere"
        ordering = ["nom"]
        verbose_name = "Filière"
        verbose_name_plural = "Filières"
        constraints = [
            models.UniqueConstraint(
                fields=["departement", "nom"],
                name="unique_filiere_departement"
            )
        ]

    def __str__(self):
        return self.nom


class Groupe(models.Model):
    code = models.CharField(max_length=30)
    nom = models.CharField(max_length=100)
    filiere = models.ForeignKey(
        Filiere,
        on_delete=models.PROTECT,
        related_name="groupes"
    )
    niveau = models.ForeignKey(
        Niveau,
        on_delete=models.PROTECT,
        related_name="groupes"
    )
    annee_academique = models.ForeignKey(
        AnneeAcademique,
        on_delete=models.PROTECT,
        related_name="groupes"
    )
    effectif = models.PositiveIntegerField()
    actif = models.BooleanField(default=True)

    class Meta:
        db_table = "groupe"
        ordering = ["nom"]
        constraints = [
            models.UniqueConstraint(
                fields=["code", "annee_academique"],
                name="unique_groupe_annee"
            ),
            models.CheckConstraint(
                condition=models.Q(effectif__gt=0),
                name="effectif_groupe_positif"
            )
        ]

    def __str__(self):
        return f"{self.nom} - {self.annee_academique}"


class Creneau(models.Model):
    JOURS = [
        (1, "Lundi"),
        (2, "Mardi"),
        (3, "Mercredi"),
        (4, "Jeudi"),
        (5, "Vendredi"),
        (6, "Samedi"),
        (7, "Dimanche"),
    ]

    jour = models.PositiveSmallIntegerField(choices=JOURS)
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    actif = models.BooleanField(default=True)

    class Meta:
        db_table = "creneau"
        ordering = ["jour", "heure_debut"]
        verbose_name = "Créneau"
        verbose_name_plural = "Créneaux"
        constraints = [
            models.UniqueConstraint(
                fields=["jour", "heure_debut", "heure_fin"],
                name="unique_creneau_horaire"
            ),
            models.CheckConstraint(
                condition=models.Q(heure_fin__gt=models.F("heure_debut")),
                name="creneau_heures_valides"
            )
        ]

    def __str__(self):
        return (
            f"{self.get_jour_display()} : "
            f"{self.heure_debut.strftime('%H:%M')} - "
            f"{self.heure_fin.strftime('%H:%M')}"
        )