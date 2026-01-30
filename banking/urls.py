
from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),

    path("clients/", views.client_list, name="client_list"),
    path("clients/add/", views.client_add, name="client_add"),
    path("clients/<int:pk>/", views.client_detail, name="client_detail"),
    path("clients/<int:pk>/delete/", views.client_delete, name="client_delete"),

    path("clients/<int:pk>/deposit/", views.client_deposit, name="client_deposit"),
    path("clients/<int:pk>/withdraw/", views.client_withdraw, name="client_withdraw"),
    path("clients/<int:pk>/transactions/", views.client_transactions, name="client_transactions"),

    path("clients/<int:pk>/statement/", views.client_statement, name="client_statement"),
]
