from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.validators import UnicodeUsernameValidator


User = get_user_model()


class GirisFormu(AuthenticationForm):
    username = forms.CharField(
        label="Kullanıcı adı veya e-posta",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Kullanıcı adı veya e-posta"}),
    )
    password = forms.CharField(
        label="Şifre",
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Şifre"}),
    )


class KayitFormu(UserCreationForm):
    error_messages = {
        "password_mismatch": "Şifreler eşleşmiyor.",
    }

    username = forms.CharField(
        label="Kullanıcı adı",
        max_length=150,
        validators=[
            UnicodeUsernameValidator(
                message="Kullanıcı adı yalnızca harf, rakam ve @/./+/-/_ karakterlerini içerebilir."
            )
        ],
        error_messages={
            "required": "Kullanıcı adı zorunludur.",
            "max_length": "Kullanıcı adı en fazla 150 karakter olabilir.",
        },
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Kullanıcı adı"}),
    )
    email = forms.EmailField(
        label="E-posta",
        error_messages={
            "required": "E-posta adresi zorunludur.",
            "invalid": "Geçerli bir e-posta adresi girin.",
        },
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "E-posta adresi"}),
    )
    phone_number = forms.CharField(
        label="Telefon numarası",
        max_length=20,
        error_messages={
            "required": "Telefon numarası zorunludur.",
            "max_length": "Telefon numarası en fazla 20 karakter olabilir.",
        },
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "05xx xxx xx xx"}),
    )
    acik_riza = forms.BooleanField(
        label="Açık rıza",
        required=True,
        error_messages={"required": "Kayıt olmak için açık rıza metnini onaylamanız gerekir."},
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )

    class Meta:
        model = User
        fields = ("username", "email", "phone_number", "acik_riza")
        labels = {
            "username": "Kullanıcı adı",
            "email": "E-posta",
            "phone_number": "Telefon numarası",
        }
        error_messages = {
            "username": {
                "unique": "Bu kullanıcı adı zaten kullanılıyor.",
                "invalid": "Kullanıcı adı yalnızca harf, rakam ve @/./+/-/_ karakterlerini içerebilir.",
            },
            "email": {
                "unique": "Bu e-posta adresi zaten kullanılıyor.",
            },
            "phone_number": {
                "required": "Telefon numarası zorunludur.",
            },
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].label = "Şifre"
        self.fields["password1"].widget.attrs.update({"class": "form-control", "placeholder": "Şifre"})
        self.fields["password1"].error_messages.update({"required": "Şifre zorunludur."})
        self.fields["password2"].label = "Şifre tekrar"
        self.fields["password2"].widget.attrs.update({"class": "form-control", "placeholder": "Şifrenizi tekrar girin"})
        self.fields["password2"].error_messages.update({"required": "Şifre tekrarı zorunludur."})
        self.order_fields(["username", "email", "phone_number", "password1", "password2", "acik_riza"])

    def clean_username(self):
        username = self.cleaned_data.get("username", "").strip()
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Bu kullanıcı adı zaten kullanılıyor.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get("email", "").strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Bu e-posta adresi zaten kullanılıyor.")
        return email

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get("phone_number", "").strip()
        digits = "".join(character for character in phone_number if character.isdigit())
        if len(digits) < 10 or len(digits) > 15:
            raise forms.ValidationError("Geçerli bir telefon numarası girin.")
        return phone_number


class ProfilFormu(forms.ModelForm):
    first_name = forms.CharField(
        label="Ad",
        required=False,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Ad"}),
    )
    last_name = forms.CharField(
        label="Soyad",
        required=False,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Soyad"}),
    )
    phone_number = forms.CharField(
        label="Telefon numarası",
        required=False,
        max_length=20,
        error_messages={"max_length": "Telefon numarası en fazla 20 karakter olabilir."},
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "05xx xxx xx xx"}),
    )

    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "phone_number")
        labels = {
            "phone_number": "Telefon numarası",
        }
        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "E-posta"}),
        }

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get("phone_number", "").strip()
        digits = "".join(character for character in phone_number if character.isdigit())
        if phone_number and (len(digits) < 10 or len(digits) > 15):
            raise forms.ValidationError("Geçerli bir telefon numarası girin.")
        return phone_number






