from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Student, StudentCourse, Course
from django.core.exceptions import ValidationError
from django.forms import modelformset_factory
from .models import StudentCourse
from django import forms
from django.core.exceptions import ValidationError

class StudentRegisterForm(UserCreationForm):
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)
    email = forms.EmailField(required=True)

    age = forms.IntegerField(min_value=12, max_value=18)
    phone = forms.CharField()

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise ValidationError("Такий email вже існує")
        return email

class StudentCourseForm(forms.ModelForm):
    class Meta:
        model = StudentCourse
        fields = ['course', 'priority']


StudentCourseFormSet = modelformset_factory(
    StudentCourse,
    form=StudentCourseForm,
    extra=3,
    max_num=3,
    validate_max=True
)

