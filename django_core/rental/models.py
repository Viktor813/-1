import math
import requests
from django.db import models
from django.utils import timezone


class Transport(models.Model):
    class VehicleType(models.TextChoices):
        KICK_SCOOTER = 'kick_scooter', 'Электросамокат'
        REGULAR_BIKE = 'regular_bike', 'Обычный велосипед'
        ELECTRIC_BIKE = 'electric_bike', 'Электровелосипед'

    serial_number = models.CharField(max_length=50, unique=True, verbose_name='Серийный номер')
    vehicle_type = models.CharField(
        max_length=20,
        choices=VehicleType.choices,
        verbose_name='Тип транспорта'
    )

    def __str__(self):
        return f"{self.get_vehicle_type_display()} ({self.serial_number})"


class RentSession(models.Model):
    transport = models.ForeignKey(
        Transport,
        on_delete=models.CASCADE,
        related_name='sessions',
        verbose_name='Транспорт'
    )
    started_at = models.DateTimeField(default=timezone.now, verbose_name='Время старта')
    ended_at = models.DateTimeField(null=True, blank=True, verbose_name='Время завершения')
    total_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Итоговая стоимость'
    )

    def finish_trip(self, custom_minutes=None, custom_hour=None):
        if self.ended_at is not None:
            return

        self.ended_at = timezone.now()

        if custom_minutes is not None:
            duration_minutes = max(1, int(custom_minutes))
        else:
            duration_seconds = (self.ended_at - self.started_at).total_seconds()
            duration_minutes = max(1, math.ceil(duration_seconds / 60))

        hour_to_send = int(custom_hour) if custom_hour is not None else self.started_at.hour

        billing_url = 'http://127.0.0.1:5001/api/calculate'
        payload = {
            'vehicle_type': self.transport.vehicle_type,
            'minutes': duration_minutes,
            'hour': hour_to_send
        }

        response = requests.post(billing_url, json=payload, timeout=5)
        response.raise_for_status()
        data = response.json()

        self.total_cost = data['cost']
        self.save()

    def __str__(self):
        return f"Поездка #{self.id} ({self.transport.serial_number})"
