from django.contrib import admin
from .models import Patient, Doctor, PatientDoctorMapping


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender', 'contact', 'created_by', 'created_at']
    list_filter = ['gender', 'created_at']
    search_fields = ['name', 'contact']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'contact', 'email', 'experience_years', 'created_by', 'created_at']
    list_filter = ['specialization', 'created_at']
    search_fields = ['name', 'email', 'contact']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'assigned_date', 'created_by']
    list_filter = ['assigned_date']
    search_fields = ['patient__name', 'doctor__name']
    readonly_fields = ['assigned_date']
