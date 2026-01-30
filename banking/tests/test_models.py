
import pytest
from decimal import Decimal
from banking.models import Client, Transaction

pytestmark = pytest.mark.django_db

def test_deposit_creates_transaction():
    c = Client.objects.create(name="A", account_balance=Decimal("0"))
    c.deposit(Decimal("50"))
    c.refresh_from_db()

    assert c.account_balance == Decimal("50")
    assert Transaction.objects.filter(client=c, transaction_type="DEPOSIT").exists()

def test_withdraw_creates_transaction():
    c = Client.objects.create(name="B", account_balance=Decimal("100"))
    c.withdraw(Decimal("40"))
    c.refresh_from_db()

    assert c.account_balance == Decimal("60")
    assert Transaction.objects.filter(client=c, transaction_type="WITHDRAW").exists()

def test_withdraw_insufficient_funds():
    c = Client.objects.create(name="C", account_balance=Decimal("10"))

    with pytest.raises(ValueError):
        c.withdraw(Decimal("50"))
