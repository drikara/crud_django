
from django import forms
from .models import Taches

class TachesForm(forms.ModelForm):
    class Meta:
        model = Taches
        fields = ["tache"]
        widgets = {
            'tache': forms.TextInput(attrs={
                'class': 'w-65 p-2 border border-gray-300 rounded',
                'placeholder': 'Entrez votre tâche ici...',
                
            })
        }
        
   

        
        
        
    
    