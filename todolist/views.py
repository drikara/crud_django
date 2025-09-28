from django.shortcuts import render,redirect, get_object_or_404
from .forms import TachesForm
from .models import Taches

# Create your views here.
def list_tache_view(request):
    taches = Taches.objects.all()
    if request.method == "POST":
        form = TachesForm(request.POST)
        if form.is_valid():
           form.save()
           return redirect('liste_tache')
    else:
        form = TachesForm()
    context = {
        'taches':taches,
        'form':form
    }
    return render(request,"todolist/liste.html",context)


def modifier_tache_view(request, id_tache):
    tache = get_object_or_404(Taches, pk = id_tache)
    if request.method == "POST":
        form = TachesForm(request.POST ,instance=tache)
        form.save()
        return redirect("liste_tache")
    else:
        form = TachesForm(instance=tache)
    context = {
        "taches":tache,
        "form":form
    }
    return render(request,"todolist/modifier.html",context)
    

        
        
        
    
    
            
        
   
   

def supprimer_tache_view(request, id_tache):
    tache = get_object_or_404(Taches, pk=id_tache)
    tache.delete()
    return redirect("liste_tache")
    
    

    


  
        
    
