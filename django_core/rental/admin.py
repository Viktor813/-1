from django.contrib import admin
from .models import Transport, RentSession

@admin.register(Transport)
class TransportAdmin(admin.ModelAdmin):
    list_display = ('id', 'serial_number', 'vehicle_type')

@admin.register(RentSession)
class RentSessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'transport', 'started_at', 'ended_at', 'total_cost')
