from .models import Student
from django import forms

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["school_name", "school_address", "honor_received"]

    school_name = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'placeholder': 'Enter your School name'}))
    school_address = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'placeholder': 'Enter your School address'}))
    honor_received = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'placeholder': 'Enter your honor recieved'}))