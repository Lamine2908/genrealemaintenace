from django.db import models
from django.contrib.auth.models import AbstractUser


class Utilisateur(AbstractUser):
    """
    Seul le directeur (ou admin) est un utilisateur qui se connecte.
    """
    ROLE_CHOICES = [
        ('directeur', 'Directeur'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='directeur')

    def __str__(self):
        return f"{self.username} ({self.role})"


class ProfilEmploye(models.Model):

    METIER_CHOICES = [
        ('soudeur', 'Soudeur'),
        ('mecanicien', 'Mécanicien'),
        ('securite', 'Agent de sécurité'),
    ]

    metier = models.CharField(max_length=20, choices=METIER_CHOICES)
    prenom = models.CharField(max_length=100)
    nom = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='photos/', null=True, blank=True)
    matricule = models.CharField(max_length=50, unique=True)
    date_naissance = models.DateField()
    adresse = models.CharField(max_length=255)
    telephone = models.CharField(max_length=20)
    email = models.EmailField()
    date_creation = models.DateTimeField(auto_now_add=True)
    date_mise_a_jour = models.DateTimeField(auto_now=True)
    induction_hse = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.prenom} {self.nom} - {self.matricule}"

from django.db import models
from django.utils.crypto import get_random_string
import os

def default_logo_path():
    return 'media/logos/gm.png'

class FichePointage(models.Model):
    numero_fiche = models.PositiveIntegerField(unique=True)
    entreprise_nom = models.CharField(max_length=255, default='GENERALE MAINTENANCE')
    entreprise_logo = models.ImageField(upload_to='logos/', null=True, blank=True)
    date_creation = models.DateField(auto_now_add=True)
    date_debut = models.DateField()
    date_fin = models.DateField()
    horaire_quart = models.BooleanField(
        help_text="Cochez si un horaire de quart est appliqué (Jour/Nuit)"
    )
    quart_type = models.CharField(
        max_length=10,
        choices=[('jour', 'Jour'), ('nuit', 'Nuit')],
        null=True,
        blank=True
    )
    secteur_travaux = models.CharField(max_length=255)
    designation_travaux = models.TextField()

    def save(self, *args, **kwargs):
        # Générer un numéro de fiche automatiquement si nouveau
        if not self.numero_fiche:
            last_fiche = FichePointage.objects.order_by('-numero_fiche').first()
            self.numero_fiche = (last_fiche.numero_fiche + 1) if last_fiche else 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        current_num = self.numero_fiche
        super().delete(*args, **kwargs)
        # Décrémenter les fiches supérieures
        fiches = FichePointage.objects.filter(numero_fiche__gt=current_num).order_by('numero_fiche')
        for fiche in fiches:
            fiche.numero_fiche -= 1
            fiche.save()

    def __str__(self):
        return f"Fiche {self.numero_fiche} - {self.entreprise_nom}"


class LignePointage(models.Model):
    """
    Ligne de la fiche de pointage (heures par jour pour un employé).
    """
    fiche = models.ForeignKey(FichePointage, related_name='lignes', on_delete=models.CASCADE)
    employe = models.ForeignKey(ProfilEmploye, on_delete=models.CASCADE)

    lundi = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    mardi = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    mercredi = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    jeudi = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    vendredi = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    samedi = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    dimanche = models.DecimalField(max_digits=4, decimal_places=2, default=0)

    @property
    def total_heures(self):
        return (
            self.lundi + self.mardi + self.mercredi +
            self.jeudi + self.vendredi + self.samedi + self.dimanche
        )

    def __str__(self):
        return f"Ligne {self.fiche.numero_fiche} - {self.employe.matricule}"
