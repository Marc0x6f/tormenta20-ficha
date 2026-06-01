from django import forms
from django.forms import inlineformset_factory

from regras.models import Classe
from .models import NivelClasse, Personagem


class PersonagemForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = [
            'nome', 'raca', 'origem', 'divindade',
            'forca', 'destreza', 'constituicao',
            'inteligencia', 'sabedoria', 'carisma',
            'pv_atual', 'pm_atual', 'dinheiro', 'anotacoes',
        ]
        widgets = {
            'anotacoes': forms.Textarea(attrs={'rows': 3}),
        }


NivelClasseFormSet = inlineformset_factory(
    Personagem,
    NivelClasse,
    fields=['classe', 'nivel'],
    extra=1,
    can_delete=True,
)
