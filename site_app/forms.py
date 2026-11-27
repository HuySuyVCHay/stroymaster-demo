import re

from django import forms

from .models import Lead, Service


class LeadForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = ["name", "phone", "service", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Например, Дилноза"}),
            "phone": forms.TextInput(attrs={"placeholder": "+998 90 123 45 67", "inputmode": "tel"}),
            "message": forms.Textarea(attrs={"placeholder": "Площадь, район, когда хотите начать", "rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].queryset = Service.objects.filter(is_active=True)
        self.fields["service"].empty_label = "Пока не знаю, нужна консультация"
        self.fields["name"].label = "Как к вам обращаться"
        self.fields["phone"].label = "Телефон"
        self.fields["service"].label = "Что нужно сделать"
        self.fields["message"].label = "Комментарий"
        self.fields["name"].widget.attrs["autocomplete"] = "name"
        self.fields["phone"].widget.attrs["autocomplete"] = "tel"

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        digits = re.sub(r"\D", "", phone)
        if len(digits) < 9:
            raise forms.ValidationError("Укажите номер телефона полностью")
        return phone
