from django import forms
#importer le module formde django pour créer des formulaires
from django.contrib.auth import authenticate, get_user_model
#importer le modéle User intégré de django(table d'utilisateur)
User = get_user_model()

#Créer un formulaire d'inscription
class RegisterForm(forms.ModelForm):
    # hérite de ModelForm : génére authomatiquement les champs du formulaire à partir du modèle User

    password1 = forms.CharField(
        widget=forms.PasswordInput,
        min_length=8,
        label="password"
    )
    class Meta:
            #spécifie les méta-données du formulaire
        model = User
            #indique à django quel modeol utiliser pour générer les champs du formulaire
        fields = ['username', 'email']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        #cleaned_data : dictionnaire validé et netoyé des données du formulaire
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Ce username est déjà utilisé.")
        return username

    def clean_email(self):
        
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Cet email est déjà utilisé.")
        return email

    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        if not any(c.isupper() for c in password):
            raise forms.ValidationError("Le mot de passe doit contenir au moins une lettre majuscule.")

        if not any(c.isdigit() for c in password):
            raise forms.ValidationError("Le mot de passe doit contenir au moins un chiffre.")
        return password

class LoginForm(forms.Form):
    # hérite de Forms.form car on ne créer pas l'objet en base
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        data = super().clean()
        username = data.get('username')
        password = data.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if user is None:
                raise forms.ValidationError("Nom d'utilisateur ou mot de passe incorrect.")       
        
            if not user.is_active:
                raise forms.ValidationError("Ce compte est désactivé.")

            
        data['user'] = user
        return data