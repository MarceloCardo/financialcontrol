from django.shortcuts import render

# Create your views here.

# exemplo da doc: a view mais simples que existe
from django.http import HttpResponse
from dj_app.models import Financial


def index(request):
    valor = Financial.objects.using('financial').count()
    return HttpResponse(f"{valor}")

