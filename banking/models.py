
from decimal import Decimal
from django.db import models


class Client(models.Model):
    name = models.CharField(max_length=100)
    account_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    @property
    def balance(self):
        return self.account_balance

    def deposit(self, amount):
        amount = Decimal(amount)
        self.account_balance += amount
        self.save()
        Transaction.objects.create(
            client=self,
            amount=amount,
            transaction_type=Transaction.TYPE_DEPOSIT
        )

    def withdraw(self, amount):
        amount = Decimal(amount)
        if self.account_balance < amount:
            raise ValueError("Balance is too low to withdraw.")
        self.account_balance -= amount
        self.save()
        Transaction.objects.create(
            client=self,
            amount=amount,
            transaction_type=Transaction.TYPE_WITHDRAW
        )

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"<Client id={self.pk} name={self.name!r} balance={self.account_balance}>"



class Transaction(models.Model):
    TYPE_DEPOSIT = 'DEPOSIT'
    TYPE_WITHDRAW = 'WITHDRAW'
    TYPE_CHOICES = (
        (TYPE_DEPOSIT, 'Deposit'),
        (TYPE_WITHDRAW, 'Withdraw'),
    )

    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    transaction_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.client.name} | {self.transaction_type} {self.amount} PLN @ {self.date:%Y-%m-%d %H:%M}"

    def __repr__(self):
        return (f"<Transaction id={self.pk} "
                f"client_id={self.client_id} "
                f"type={self.transaction_type} "
                f"amount={self.amount} "
                f"date={self.date:%Y-%m-%d %H:%M}>")
