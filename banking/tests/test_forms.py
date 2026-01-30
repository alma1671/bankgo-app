
import pytest
from decimal import Decimal

from banking import forms
from banking.forms import ClientForm, TransactionForm
from banking.models import Client, Transaction

pytestmark = pytest.mark.django_db


def test_client_form_unique_name_case_insensitive():
    # Istnieje już "Jan" w bazie
    Client.objects.create(name="Jan")
    # Próbujemy dodać "jan" -> powinno być niepoprawne (walidacja unikalności)
    form = ClientForm(data={"name": "jan"})
    assert not form.is_valid()
    assert "już istnieje" in form.errors["name"][0]


def test_transaction_form_rejects_negative_amount():
    c = Client.objects.create(name="Neg", account_balance=Decimal("100.00"))

    form = TransactionForm(
        data={"amount": "-5.00", "transaction_type": Transaction.TYPE_DEPOSIT},
        client=c
    )

    assert not form.is_valid()
    assert "0.01" in form.errors["amount"][0]


def test_transaction_form_withdraw_exceeds_balance_is_invalid():
    c = Client.objects.create(name="NoFunds", account_balance=Decimal("10.00"))

    form = TransactionForm(
        data={"amount": "50.00", "transaction_type": Transaction.TYPE_WITHDRAW},
        client=c
    )

    assert not form.is_valid()
    assert any("Brak wystarczających środków" in msg for msg in form.non_field_errors())


def test_transaction_form_deposit_valid():
    c = Client.objects.create(name="DepoOK", account_balance=Decimal("0.00"))

    form = TransactionForm(
        data={"amount": "25.00", "transaction_type": Transaction.TYPE_DEPOSIT},
        client=c
    )
    assert form.is_valid(), form.errors


def test_transaction_form_withdraw_valid_when_balance_sufficient():
    c = Client.objects.create(name="WdrawOK", account_balance=Decimal("40.00"))

    form = TransactionForm(
        data={"amount": "15.00", "transaction_type": Transaction.TYPE_WITHDRAW},
        client=c
    )
    assert form.is_valid(), form.errors
