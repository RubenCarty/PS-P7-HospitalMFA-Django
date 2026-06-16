from django import forms
from .models import ExpedienteClinico


class ExpedienteForm(forms.ModelForm):
    class Meta:
        model   = ExpedienteClinico
        fields  = ['paciente', 'medico', 'diagnostico', 'medicacion',
                   'notas_clinicas', 'alergias', 'antecedentes']
        widgets = {
            'diagnostico':    forms.Textarea(attrs={'rows': 4}),
            'medicacion':     forms.Textarea(attrs={'rows': 3}),
            'notas_clinicas': forms.Textarea(attrs={'rows': 4}),
            'alergias':       forms.Textarea(attrs={'rows': 2}),
            'antecedentes':   forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'diagnostico':    'Diagnóstico',
            'medicacion':     'Medicación prescrita',
            'notas_clinicas': 'Notas clínicas',
            'alergias':       'Alergias conocidas',
            'antecedentes':   'Antecedentes médicos',
        }
