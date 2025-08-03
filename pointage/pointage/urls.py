"""
URL configuration for pointage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from gestion import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard', views.dashboard, name='dashboard'),

    # Employés - page d'accueil
    path('employes/', views.employes_home, name='employes_home'),
    path('liste_employes/', views.liste_employes, name='liste_employes'),
    path('employes/ajouter/', views.ajouter_employe, name='ajouter_employe'),
    path('employes/<int:pk>/', views.detail_employe, name='detail_employe'),
    path('employes/<int:pk>/modifier/', views.modifier_employe, name='modifier_employe'),
    path('employes/<int:pk>/supprimer/', views.supprimer_employe, name='supprimer_employe'),
    path('employes/<int:pk>/pdf/', views.employe_pdf, name='employe_pdf'),

    # Fiches - page d'accueil
    path('fiches/ajouter/', views.ajouter_fiche, name='ajouter_fiche'),
    path('fiches/modifier/<int:fiche_id>/', views.modifier_fiche, name='modifier_fiche'),
    path('fiches/', views.fiches_home, name='fiches_home'),
    path('fiches/liste/', views.liste_fiches, name='liste_fiches'),
    path('fiches/<int:pk>/', views.detail_fiche, name='detail_fiche'),
    path('fiches/<int:pk>/pdf/', views.export_pdf, name='export_pdf'),
    
    path('gm/', views.page_web, name='page_web')
]
from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)