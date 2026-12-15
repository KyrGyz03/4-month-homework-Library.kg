from django import forms
from .models import CommentCloth

class CommentForm(forms.ModelForm):
    comment = forms.CharField(
        label='Комментарий',
        widget=forms.Textarea(attrs={
            'rows': 1,
            'placeholder': 'Напишите комментарий...',
        }),
    )

    class Meta:
        model = CommentCloth
        fields = ('comment', 'mark')
        widgets = {
            'mark': forms.NumberInput(attrs={
                'min': 1,
                'max': 5,
                'step': 0.1,
            }),
        }