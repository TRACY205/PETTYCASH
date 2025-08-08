from django import forms
from .models import ExpenseEntry

class ExpenseUploadForm(forms.ModelForm):
    class Meta:
        model = ExpenseEntry
        fields = ['description', 'amount', 'date', 'category', 'receipt']  # adjust based on your model


