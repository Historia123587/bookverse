from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    shipping_address = forms.CharField(widget=forms.Textarea)
    mobile_number = forms.CharField(max_length=15)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'shipping_address', 'mobile_number']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            user.userprofile.shipping_address = self.cleaned_data['shipping_address']
            user.userprofile.mobile_number = self.cleaned_data['mobile_number']
            user.userprofile.save()
        return user