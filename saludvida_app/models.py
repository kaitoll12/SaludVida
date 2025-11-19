from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
import re

def validar_nombre(nombre):
    partes = nombre.split()
    if len(partes) < 2 or any(len(p) < 3 for p in partes):
        raise ValidationError("El nombre debe tener al menos dos palabras de tres letras cada una.")

def validar_rut(rut):
    if not re.match(r'^\d{7,8}-[\dkK]$', rut):
        raise ValidationError("Formato de RUT inválido (Ej: 12345678-9).")

class Medico(models.Model):
    nombre_completo = models.CharField(max_length=100, validators=[validar_nombre])
    rut = models.CharField(max_length=12, unique=True, validators=[validar_rut])
    especialidad = models.CharField(max_length=50)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.nombre_completo} - {self.especialidad}"


class Paciente(models.Model):
    nombre_completo = models.CharField(max_length=100, validators=[validar_nombre])
    rut = models.CharField(max_length=12, unique=True, validators=[validar_rut])
    fecha_nacimiento = models.DateField()
    sexo = models.CharField(max_length=1, choices=[('M','Masculino'), ('F','Femenino'), ('O','Otro')])
    telefono = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.nombre_completo


class Cita(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)
    especialidad = models.CharField(max_length=50)
    fecha_cita = models.DateField()
    hora_cita = models.TimeField()
    observaciones = models.TextField(blank=True, null=True)

    def clean(self):
        if not self.fecha_cita or not self.hora_cita or not self.medico or not self.especialidad:
            return

        hoy = timezone.now().date()

        if self.fecha_cita < hoy:
            raise ValidationError("La fecha no puede ser anterior al día actual.")

        if self.especialidad != self.medico.especialidad:
            raise ValidationError("La especialidad debe coincidir con la del médico.")

        duplicada = Cita.objects.filter(
            paciente=self.paciente,
            especialidad=self.especialidad,
            fecha_cita=self.fecha_cita
        ).exclude(id=self.id).exists()

        if duplicada:
            raise ValidationError("El paciente ya tiene una cita en esa especialidad para ese día.")

        conflicto = Cita.objects.filter(
            medico=self.medico,
            fecha_cita=self.fecha_cita,
            hora_cita=self.hora_cita
        ).exclude(id=self.id).exists()

        if conflicto:
            raise ValidationError("El médico ya tiene una cita en ese horario.")

    def __str__(self):
        return f"{self.paciente} con {self.medico} el {self.fecha_cita}"
