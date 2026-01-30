
from decimal import Decimal
from django import forms
from banking.models import Client, Transaction

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["name"]
        labels = {"name": "Imię / nazwa klienta"}
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "np. Jan Kowalski"})
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Nazwa nie może być pusta.")

        if Client.objects.filter(name__iexact=name).exists():
            raise forms.ValidationError("Klient o takiej nazwie już istnieje.")

        return name
class TransactionForm(forms.Form):
    amount = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        min_value=Decimal("0.01"),
        label="Kwota (PLN)"
    )

    transaction_type = forms.CharField(widget=forms.HiddenInput())

    def __init__(self, *args, client=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.client = client

    def clean(self):
        cleaned = super().clean()

        ttype = (cleaned.get("transaction_type") or "").upper()
        amount = cleaned.get("amount")

        if amount is None:
            return cleaned

        amount = Decimal(amount)

        if ttype == Transaction.TYPE_WITHDRAW:
            if self.client and amount > self.client.account_balance:
                raise forms.ValidationError("Brak wystarczających środków na koncie.")

        return cleaned
