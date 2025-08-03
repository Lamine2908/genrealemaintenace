from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import ProfilEmploye, FichePointage
from .forms import ProfilEmployeForm
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.forms import modelformset_factory
from .models import FichePointage, LignePointage
from .forms import FichePointageForm, LignePointageForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import FichePointageForm
from django.shortcuts import render, redirect
from django.forms import modelformset_factory
from django.contrib import messages
from .forms import FichePointageForm, LignePointageFormSet
from .models import FichePointage, LignePointage


def login_view(request):
    """
    Connexion avec username et mot de passe (pas d'email).
    """
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')  # après connexion
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")

    return render(request, 'gestion/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request, 'gestion/dashboard.html')


from django.db.models import Q
from django.shortcuts import render
from .models import ProfilEmploye

@login_required
def liste_employes(request):
    query = request.GET.get('q', '').strip()

    employes = ProfilEmploye.objects.all()
    if query:
        employes = employes.filter(
            Q(prenom__icontains=query) |
            Q(nom__icontains=query) |
            Q(adresse__icontains=query) |
            Q(matricule__icontains=query)
        )

    context = {
        'employes': employes,
        'query': query
    }
    return render(request, 'employe/employes_liste.html', context)


@login_required
def employes_home(request):
    return render(request, 'employe/employes_home.html')

@login_required
def fiches_home(request):
    return render(request, 'gestion/fiches_home.html')


@login_required
def detail_employe(request, pk):
    employe = get_object_or_404(ProfilEmploye, pk=pk)
    return render(request, 'employe/employe_detail.html', {'employe': employe})


@login_required
def ajouter_employe(request):
    if request.method == 'POST':
        form = ProfilEmployeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_employes')
    else:
        form = ProfilEmployeForm()
    return render(request, 'employe/employe_form.html', {
        'form': form,
        'titre': 'Ajouter un employé'
    })


@login_required
def modifier_employe(request, pk):
    employe = get_object_or_404(ProfilEmploye, pk=pk)
    if request.method == 'POST':
        form = ProfilEmployeForm(request.POST, request.FILES, instance=employe)
        if form.is_valid():
            form.save()
            return redirect('liste_employes')
    else:
        form = ProfilEmployeForm(instance=employe)
    return render(request, 'employe/employe_form.html', {'form': form, 'titre': 'Modifier un employé'})


@login_required
def supprimer_employe(request, pk):
    employe = get_object_or_404(ProfilEmploye, pk=pk)
    if request.method == 'POST':
        employe.delete()
        return redirect('liste_employes')
    return render(request, 'employe/employe_confirmer_suppression.html', {'employe': employe})


@login_required
def employe_pdf(request, pk):
    employe = get_object_or_404(ProfilEmploye, pk=pk)
    html_string = render_to_string('employe/employe_pdf.html', {'employe': employe})
    pdf = HTML(string=html_string).write_pdf()
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'filename=employe_{employe.matricule}.pdf'
    return response

def ajouter_fiche(request):
    if request.method == "POST":
        fiche_form = FichePointageForm(request.POST, request.FILES)
        formset = LignePointageFormSet(request.POST, queryset=LignePointage.objects.none())

        if fiche_form.is_valid() and formset.is_valid():
            fiche = fiche_form.save()
            lignes = formset.save(commit=False)
            for ligne in lignes:
                ligne.fiche = fiche
                ligne.save()
            messages.success(request, "Fiche créée avec succès.")
            return redirect("liste_fiches")
    else:
        fiche_form = FichePointageForm()
        formset = LignePointageFormSet(queryset=LignePointage.objects.none())

    return render(request, "gestion/ajouter_fiche.html", {
        "fiche_form": fiche_form,
        "formset": formset,
    })



def modifier_fiche(request, fiche_id):
    fiche = get_object_or_404(FichePointage, id=fiche_id)

    # Formset pour les lignes
    LignePointageFormSet = modelformset_factory(
        LignePointage,
        form=LignePointageForm,
        extra=0,          # Pas de lignes supplémentaires automatiques
        can_delete=True   # Permet de supprimer une ligne
    )

    if request.method == "POST":
        fiche_form = FichePointageForm(request.POST, request.FILES, instance=fiche)
        formset = LignePointageFormSet(
            request.POST,
            queryset=LignePointage.objects.filter(fiche=fiche)
        )

        if fiche_form.is_valid() and formset.is_valid():
            fiche = fiche_form.save()

            # Sauvegarder les lignes modifiées
            lignes = formset.save(commit=False)
            for ligne in lignes:
                ligne.fiche = fiche
                ligne.save()

            # Supprimer les lignes cochées "DELETE"
            for ligne in formset.deleted_objects:
                ligne.delete()

            messages.success(request, "Fiche modifiée avec succès.")
            return redirect("liste_fiches")
        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
    else:
        fiche_form = FichePointageForm(instance=fiche)
        formset = LignePointageFormSet(queryset=LignePointage.objects.filter(fiche=fiche))

    return render(request, "gestion/modifier_fiche.html", {
        "fiche": fiche,
        "fiche_form": fiche_form,
        "formset": formset,
    })


@login_required
def liste_fiches(request):
    fiches = FichePointage.objects.all()
    return render(request, 'gestion/liste_fiches.html', {'fiches': fiches})


@login_required
def detail_fiche(request, pk):
    fiche = get_object_or_404(FichePointage, pk=pk)
    return render(request, 'gestion/detail_fiche.html', {'fiche': fiche})


@login_required
def export_pdf(request, pk):
    fiche = get_object_or_404(FichePointage, pk=pk)
    html_string = render_to_string('gestion/pdf_fiche.html', {'fiche': fiche})
    html = HTML(string=html_string)
    pdf = html.write_pdf()
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename=fiche_{fiche.numero_fiche}.pdf'
    return response

def page_web(request):
    return render(request, 'gm.html')