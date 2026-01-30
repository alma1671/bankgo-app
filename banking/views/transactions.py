
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from decimal import Decimal

from banking.models import Client, Transaction
from banking.forms import TransactionForm


def client_deposit(request, pk: int):
    client = get_object_or_404(Client, pk=pk)

    if request.method == "POST":
        # ❗ POPRAWKA: musi być request.POST
        form = TransactionForm(request.POST, client=client, initial={
            "transaction_type": Transaction.TYPE_DEPOSIT
        })
        if form.is_valid():
            amount = form.cleaned_data["amount"]
            client.deposit(amount)
            messages.success(request, f"Wpłacono {amount} PLN")
            return redirect("client_detail", pk=pk)
    else:
        form = TransactionForm(client=client, initial={
            "transaction_type": Transaction.TYPE_DEPOSIT
        })

    return render(request, "banking/transaction.html", {
        "client": client,
        "form": form,
        "mode": "deposit"
    })


def client_withdraw(request, pk: int):
    client = get_object_or_404(Client, pk=pk)

    if request.method == "POST":
        # ❗ POPRAWKA: musi być request.POST
        form = TransactionForm(request.POST, client=client, initial={
            "transaction_type": Transaction.TYPE_WITHDRAW
        })
        if form.is_valid():
            amount = form.cleaned_data["amount"]
            try:
                client.withdraw(amount)
                messages.success(request, f"Wypłacono {amount} PLN")
                return redirect("client_detail", pk=pk)
            except ValueError:
                messages.error(request, "Brak środków na koncie.")
                form.add_error("amount", "Brak środków na koncie.")
    else:
        form = TransactionForm(client=client, initial={
            "transaction_type": Transaction.TYPE_WITHDRAW
        })

    return render(request, "banking/transaction.html", {
        "client": client,
        "form": form,
        "mode": "withdraw"
    })


def client_transactions(request, pk: int):
    client = get_object_or_404(Client, pk=pk)
    transactions = client.transaction_set.all()
    return render(request, "banking/transactions_list.html", {
        "client": client,
        "transactions": transactions
    })


def client_statement(request, pk: int):
    client = get_object_or_404(Client, pk=pk)
    transactions = client.transaction_set.all()

    total_deposits = transactions.filter(
        transaction_type=Transaction.TYPE_DEPOSIT
    ).aggregate(s=Sum('amount'))['s'] or Decimal("0")

    total_withdraws = transactions.filter(
        transaction_type=Transaction.TYPE_WITHDRAW
    ).aggregate(s=Sum('amount'))['s'] or Decimal("0")

    return render(request, "banking/statement.html", {
        "client": client,
        "transactions": transactions,
        "total_deposits": total_deposits,
        "total_withdraws": total_withdraws,
        "current_balance": client.account_balance,
    })
