
from django import forms
from .models import Complaint

class ComplaintForm(forms.ModelForm):

    class Meta:
        model = Complaint
        fields = [
            'citizen_name',
            'title',
            'category',
            'location',
            'description'
        ]

        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }
