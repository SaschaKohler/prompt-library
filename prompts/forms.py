from django import forms
from django.utils.translation import gettext_lazy as _, ngettext_lazy
from .models import Prompt, Rating, Favorite

class PromptForm(forms.ModelForm):
    categories = forms.ModelMultipleChoiceField(
        queryset=None,  # Will be set in __init__
        widget=forms.SelectMultiple(attrs={'class': 'form-select'}),
        required=False
    )
    tags = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': _('Enter tags separated by commas')
        }),
        help_text=_('Separate tags with commas')
    )

    class Meta:
        model = Prompt
        fields = ['title', 'description', 'use_case', 'content', 'categories', 'tags', 'language']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'description': forms.TextInput(attrs={'class': 'form-input'}),
            'use_case': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 3,
                'placeholder': _('Where/when this prompt works best (context, audience, constraints)')
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 8
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from categories.models import Category
        self.fields['categories'].queryset = Category.objects.all()

    def clean_tags(self):
        tags = self.cleaned_data.get('tags', '')
        return ','.join(tag.strip() for tag in tags.split(',') if tag.strip())

class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['score']
        widgets = {
            'score': forms.RadioSelect(choices=[(1, _('1 star')), (2, _('2 stars')), (3, _('3 stars')), (4, _('4 stars')), (5, _('5 stars'))]),
        }

class FavoriteForm(forms.ModelForm):
    class Meta:
        model = Favorite
        fields = []  # No fields, just the action
