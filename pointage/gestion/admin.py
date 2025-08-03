from django.contrib import admin
from .models import Utilisateur, ProfilEmploye, FichePointage, LignePointage

admin.site.register(Utilisateur)
admin.site.register(ProfilEmploye)
admin.site.register(FichePointage)
admin.site.register(LignePointage)
