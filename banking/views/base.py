
from django.shortcuts import render
from banking.models import Client

def index(request):
    clients_count = Client.objects.count()
    total_balance = sum(c.account_balance for c in Client.objects.all())
    return render(request, "banking/index.html", {
        "clients_count": clients_count,
        "total_balance": total_balance,
    })
