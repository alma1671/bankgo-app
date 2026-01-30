
import pytest
from decimal import Decimal
from django.urls import reverse
from banking.models import Client, Transaction

pytestmark = pytest.mark.django_db

def test_add_client_view(client):
    url = reverse("client_add")
    resp = client.post(url, data={"name": "Nowy"})
    assert resp.status_code == 302
    assert Client.objects.filter(name="Nowy").exists()

def test_delete_client_view(client):
    c = Client.objects.create(name="X", account_balance=Decimal("0"))
    url = reverse("client_delete", kwargs={"pk": c.pk})
    resp = client.get(url)
    assert resp.status_code == 302
    assert not Client.objects.filter(pk=c.pk).exists()


def test_statement_view(client):
    c = Client.objects.create(name="S", account_balance=Decimal("0"))
    c.deposit(Decimal("100"))
    c.withdraw(Decimal("40"))

    url = reverse("client_statement", kwargs={"pk": c.pk})
    resp = client.get(url)

    assert resp.status_code == 200

    text = resp.content.decode("utf-8", errors="ignore")
    assert "Wyciąg" in text



