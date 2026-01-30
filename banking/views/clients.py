
from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from banking.models import Client
from banking.forms import ClientForm

def client_list(request):
    clients = Client.objects.all()
    return render(request, "banking/clients_list.html", {"clients": clients})

def client_add(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save()
            messages.success(request, f"Utworzono klienta: {client.name}")
            return redirect("client_detail", pk=client.pk)
    else:
        form = ClientForm()
    return render(request, "banking/add_client.html", {"form": form})

def client_detail(request, pk: int):
    client = get_object_or_404(Client, pk=pk)
    recent_tx = client.transaction_set.all()[:5]
    return render(request, "banking/client_detail.html", {
        "client": client,
        "recent_tx": recent_tx,
    })

def client_delete(request, pk: int):
    client = get_object_or_404(Client, pk=pk)
    name = client.name
    client.delete()
    messages.success(request, f"Usunięto klienta: {name}")
    return redirect("client_list")

def all_balances(request):
    clients = Client.objects.all()
    total_balance = sum((c.account_balance for c in clients), start=Decimal("0"))
    return render(request, "banking/all_balances.html", {
        "clients": clients,
        "total_balance": total_balance,
    })
