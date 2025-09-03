from django.shortcuts import redirect, render, get_object_or_404
from .models import Employe
from .forms import EmployeForm

def getEmployes(request):
    employes = Employe.objects.all()
    return render(request, 'employe/list.html', {'employes' : employes})

def postEmployes(request):
    form = EmployeForm(request.POST or None)
    if form.is_valid() :
        form.save()
        return redirect('liste_employe')
    return render(request, 'employe/formulaire.html', {'form' : form})

def putEmployes(request, id):
    employe = get_object_or_404(Employe, id=id)
    form = EmployeForm(request.POST or None, instance=employe)
    if form.is_valid() :
        form.save()
        return redirect('liste_employe')
    return render(request, 'employe/formulaire.html', {'form' : form})

def deleteEmploye(request, id):
    employe = get_object_or_404(Employe, id=id)
    if request.method == "POST":
        employe.delete()
        return redirect('liste_employe')
    return render(request, 'employe/confirm_delete.html', {'employe' : employe})

