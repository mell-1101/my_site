from django import forms
from website.models import Contact,Newsletter
from captcha.fields import CaptchaField
class Nameform(forms.Form):
    name=forms.CharField(max_length=255)
    email=forms.EmailField()
    subject=forms.CharField(max_length=255)
    message=forms.CharField(widget=forms.Textarea)


class Contactform(forms.ModelForm):
    captcha = CaptchaField()
    
    class Meta:
        model=Contact
        fields='__all__'
        

class Newsletterform(forms.ModelForm):
    class Meta:
        model=Newsletter
        fields='__all__'
