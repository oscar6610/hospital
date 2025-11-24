from django.contrib import admin
from .models import Doctor, Madre, Parto, RecienNacido



class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'especialidad', 'telefono', 'correo', 'created_by', 'updated_by', 'created_at', 'updated_at') 
    search_fields = ('nombre', 'especialidad')
    list_filter = ('especialidad',)

    fieldsets = (
        ('Campos obligatorios', {
            'fields': ('nombre', 'especialidad')
        }),
        ('Campos opcionales', {
            'fields': ('telefono', 'correo'),
            'classes': ('collapse',)  
        }),
    )



class MadreAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'edad', 'rut', 'telefono', 'direccion', 'created_by', 'updated_by', 'created_at', 'updated_at')
    search_fields = ('nombre', 'rut')
    list_filter = ('edad',)

    fieldsets = (
        ('Campos obligatorios', {
            'fields': ('nombre', 'rut', 'edad')
        }),
        ('Campos opcionales', {
            'fields': ('telefono', 'direccion'),
            'classes': ('collapse',)
        }),
    )



class PartoAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'doctor', 'madre', 'detalles', 'created_by', 'updated_by', 'created_at', 'updated_at')
    search_fields = ('doctor__nombre', 'madre__nombre')
    list_filter = ('fecha', 'doctor')

    fieldsets = (
        ('Campos obligatorios', {
            'fields': ('fecha', 'doctor', 'madre')
        }),
        ('Campos opcionales', {
            'fields': ('detalles',),
        }),
    )


class RecienNacidoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'sexo', 'peso', 'parto', 'detalles', 'created_by', 'updated_by', 'created_at', 'updated_at')
    search_fields = ('nombre', 'parto__madre__nombre')
    list_filter = ('sexo',)

    fieldsets = (
        ('Campos obligatorios', {
            'fields': ('nombre', 'sexo', 'parto')
        }),
        ('Campos opcionales', {
            'fields': ('detalles',),
            'classes': ('collapse',)
        }),
    )



# Register your models here.
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Madre, MadreAdmin)
admin.site.register(Parto, PartoAdmin)
admin.site.register(RecienNacido, RecienNacidoAdmin)
