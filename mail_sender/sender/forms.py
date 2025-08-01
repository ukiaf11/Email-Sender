from django import forms

class EmailForm(forms.Form):
    email = forms.EmailField(label='Email')
    subject = forms.CharField(label='Subject')
    message = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 2, 'cols': 27}),
        max_length=500,
    )
    file = forms.FileField(required=False)




