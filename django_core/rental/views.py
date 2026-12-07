from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Transport, RentSession


def index(request):
    if Transport.objects.count() == 0:
        Transport.objects.create(serial_number='SC-101', vehicle_type=Transport.VehicleType.KICK_SCOOTER)
        Transport.objects.create(serial_number='BK-202', vehicle_type=Transport.VehicleType.REGULAR_BIKE)
        Transport.objects.create(serial_number='EB-303', vehicle_type=Transport.VehicleType.ELECTRIC_BIKE)

    transports = Transport.objects.all()
    sessions = RentSession.objects.select_related('transport').order_by('-id')
    return render(request, 'rental/index.html', {
        'transports': transports,
        'sessions': sessions
    })


def start_rent(request, transport_id):
    if request.method == 'POST':
        transport = get_object_or_404(Transport, id=transport_id)
        RentSession.objects.create(transport=transport)
        messages.success(request, f'Поездка на {transport.serial_number} началась!')
    return redirect('index')


def finish_rent(request, session_id):
    if request.method == 'POST':
        session = get_object_or_404(RentSession, id=session_id)
        custom_minutes = request.POST.get('custom_minutes')
        custom_hour = request.POST.get('custom_hour')

        minutes_val = int(custom_minutes) if custom_minutes and custom_minutes.strip() else None
        hour_val = int(custom_hour) if custom_hour and custom_hour.strip() else None

        try:
            session.finish_trip(custom_minutes=minutes_val, custom_hour=hour_val)
            messages.success(request, f'Поездка #{session.id} завершена. Списано: {session.total_cost} ₽')
        except Exception as e:
            messages.error(request, f'Не удалось рассчитать поездку. Убедитесь, что сервис тарификации запущен. ({e})')

    return redirect('index')
