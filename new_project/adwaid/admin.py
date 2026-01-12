from django.contrib import admin
from .models import adwaid,offers
class AdwaidAdmin(admin.ModelAdmin):
    list_display=('name','price','stock')
class OfferAdmin(admin.ModelAdmin):
    list_display=('coupen','discount')
# Register your models here.
admin.site.register(adwaid,AdwaidAdmin)
admin.site.register(offers,OfferAdmin)