from django import forms
from django.contrib.auth.forms import UserCreationForm as BaseUserCreationForm
from .models import User

class UserCreationForm(BaseUserCreationForm):
    """
    A custom user creation form that includes the user's role.
    """
    role = forms.ChoiceField(choices=User.USER_ROLES, required=True, widget=forms.RadioSelect)

    class Meta(BaseUserCreationForm.Meta):
        model = User
        fields = BaseUserCreationForm.Meta.fields + ('role',)