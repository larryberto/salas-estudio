from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Sala, Reserva
from .forms import ReservaForm

def lista_salas(request):
    salas = Sala.objects.filter(activa=True)
    return render(request, 'reservas/lista_salas.html', {'salas': salas})

def detalle_sala(request, sala_id):
    sala = get_object_or_404(Sala, pk=sala_id)
    reserva_actual = sala.get_reserva_actual()
    
    form = None
    if sala.esta_disponible:
        if request.method == 'POST':
            form = ReservaForm(request.POST)
            if form.is_valid():
                reserva = form.save(commit=False)
                reserva.sala = sala
                reserva.save()
                messages.success(request, '¡Sala reservada con éxito por 2 horas!')
                return redirect('lista_salas')
        else:
            form = ReservaForm()
    
    context = {
        'sala': sala,
        'reserva_actual': reserva_actual,
        'form': form
    }
    return render(request, 'reservas/detalle_sala.html', context)
