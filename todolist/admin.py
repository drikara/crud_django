from django.contrib import admin
from .forms import TachesForm
from .models import Taches
# Register your models here.

admin.site.register(Taches)
