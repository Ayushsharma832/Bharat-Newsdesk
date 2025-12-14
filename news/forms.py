from django import forms
from .models import News, State, District


class NewsForm(forms.ModelForm):
    state = forms.ModelChoiceField(
        queryset=State.objects.all(),
        empty_label="Select State",
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'state-select'})
    )
    district = forms.ModelChoiceField(
        queryset=District.objects.none(),
        empty_label="Select District",
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'district-select'})
    )
    
    class Meta:
        model = News
        fields = ['title', 'description', 'state', 'district']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter news title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 8, 'placeholder': 'Enter news description'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'state' in self.data:
            try:
                state_id = int(self.data.get('state'))
                self.fields['district'].queryset = District.objects.filter(state_id=state_id)
            except (ValueError, TypeError):
                pass
        elif self.instance.pk:
            self.fields['district'].queryset = self.instance.state.districts.all()
