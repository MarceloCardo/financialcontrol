from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.

class Financial(models.Model):
    id = models.IntegerField(_("id"),primary_key=True)
    date = models.DateField(_("data"),auto_now=False, auto_now_add=False)
    month_name = models.CharField(_("Nome do Mês"), max_length=20)
    month_number = models.IntegerField(_("Numero do mês"))
    year = models.IntegerField(_("Ano"))
    name = models.CharField(_("Nome"),max_length=50)
    amount = models.DecimalField(_("Valor"), max_digits=10, decimal_places=2)
    unique_key = models.CharField(_("Chave"), max_length=64, unique=True)
    class Meta:
        managed = False
        db_table = "nubankFinance"