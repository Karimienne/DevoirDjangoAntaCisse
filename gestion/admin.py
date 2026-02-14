from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Livre, Emprun


admin.site.register(Livre)
admin.site.register(Emprun)
