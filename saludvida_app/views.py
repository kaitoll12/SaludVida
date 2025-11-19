from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from functools import wraps

from .models import Medico, Paciente, Cita
from .forms import MedicoForm, PacienteForm, CitaForm


def requiere_login(func):
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('/permiso-denegado/')
        return func(request, *args, **kwargs)
    return wrapper

def index(request):
    return render(request, 'index.html')


def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('/')
        messages.error(request, 'Credenciales incorrectas')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')


def permiso_denegado(request):
    return render(request, 'permiso_denegado.html')


@requiere_login
def lista_medicos(request):
    medicos = Medico.objects.all()
    return render(request, 'medicos/lista.html', {'medicos': medicos})


@requiere_login
def nuevo_medico(request):
    form = MedicoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Médico registrado correctamente.')
        return redirect('lista_medicos')
    return render(request, 'medicos/form.html', {'form': form})


@requiere_login
def editar_medico(request, pk):
    medico = Medico.objects.get(id=pk)
    form = MedicoForm(request.POST or None, instance=medico)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Médico actualizado correctamente.')
        return redirect('lista_medicos')

    return render(request, 'medicos/form.html', {'form': form})


@requiere_login
def eliminar_medico(request, pk):
    medico = Medico.objects.get(id=pk)
    if request.method == 'POST':
        medico.delete()
        messages.success(request, 'Médico eliminado correctamente.')
        return redirect('lista_medicos')

    return render(request, 'medicos/confirmar_eliminar.html', {'obj': medico})

@requiere_login
def lista_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'pacientes/lista.html', {'pacientes': pacientes})


@requiere_login
def nuevo_paciente(request):
    form = PacienteForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Paciente registrado correctamente.')
        return redirect('lista_pacientes')
    return render(request, 'pacientes/form.html', {'form': form})


@requiere_login
def editar_paciente(request, pk):
    paciente = Paciente.objects.get(id=pk)
    form = PacienteForm(request.POST or None, instance=paciente)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Paciente actualizado correctamente.")
        return redirect('lista_pacientes')

    return render(request, 'pacientes/form.html', {'form': form})


@requiere_login
def eliminar_paciente(request, pk):
    paciente = Paciente.objects.get(id=pk)
    if request.method == 'POST':
        paciente.delete()
        messages.success(request, "Paciente eliminado correctamente.")
        return redirect('lista_pacientes')

    return render(request, 'pacientes/confirmar_eliminar.html', {'obj': paciente})

@requiere_login
def lista_citas(request):
    citas = Cita.objects.all()
    return render(request, 'citas/lista.html', {'citas': citas})


@requiere_login
def nueva_cita(request):
    form = CitaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Cita registrada correctamente.')
        return redirect('lista_citas')
    return render(request, 'citas/form.html', {'form': form})


@requiere_login
def editar_cita(request, pk):
    cita = Cita.objects.get(id=pk)
    form = CitaForm(request.POST or None, instance=cita)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Cita actualizada correctamente.')
        return redirect('lista_citas')

    return render(request, 'citas/form.html', {'form': form})


@requiere_login
def eliminar_cita(request, pk):
    cita = Cita.objects.get(id=pk)

    if request.method == 'POST':
        cita.delete()
        messages.success(request, 'Cita eliminada correctamente.')
        return redirect('lista_citas')

    return render(request, 'citas/confirmar_eliminar.html', {'obj': cita})
