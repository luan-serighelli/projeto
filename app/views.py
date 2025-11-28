from django.shortcuts import render
from django.views.generic import (
    CreateView, ListView, UpdateView, DetailView, DeleteView
)
from django.urls import reverse_lazy
from .models import Cliente

# Create your views here.

class ClienteCreateView(CreateView):
    model = Cliente
    fields = "__all__"
    template_name = "form_cliente.html"
    success_url="lista_clientes"

class ClienteListView(ListView):
    model = Cliente
    template_name = "lista_clientes.html"
    ordering = ['nome']

class ClienteUpdateView(UpdateView):
    model = Cliente
    fields = {"nome", "data_nascimento", "email", "profissao"}
    template_name = "form_cliente.html"
    success_url = reverse_lazy("lista_clientes")

class ClienteDetailView(DetailView):
    model = Cliente
    template_name = "lista_cliente.html"
    context_object_name = "cli"

class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = "remover_cliente.html"
    success_url = reverse_lazy("lista_clientes")