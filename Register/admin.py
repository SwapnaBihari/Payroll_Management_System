from django.contrib import admin

# Register your models here.
from .models import Register_Master,Profile_Master
admin.site.register(Register_Master)
admin.site.register(Profile_Master)
