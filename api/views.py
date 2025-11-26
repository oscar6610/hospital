from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Doctor,Madre,Parto,RecienNacido
from django.utils.dateparse import parse_date
from django.db.models import Count

from rest_framework.viewsets import ModelViewSet
from .serializers import DoctorSerializer, MadreSerializer, PartoSerializer, RecienNacidoSerializer
from rest_framework import permissions



class DoctorViewSet(ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.DjangoModelPermissions]


    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)

class MadreViewSet(ModelViewSet):
    queryset = Madre.objects.all()
    serializer_class = MadreSerializer
    permission_classes = [permissions.DjangoModelPermissions]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)

class PartoViewSet(ModelViewSet):
    queryset = Parto.objects.all()
    serializer_class = PartoSerializer
    permission_classes = [permissions.DjangoModelPermissions]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)

class RecienNacidoViewSet(ModelViewSet):
    queryset = RecienNacido.objects.all()
    serializer_class = RecienNacidoSerializer
    permission_classes = [permissions.DjangoModelPermissions]
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)































@csrf_exempt
def estadisticas_partos(request):
    fecha_inicio = request.GET.get("fecha_inicio")
    fecha_fin = request.GET.get("fecha_fin")
    
    if not fecha_inicio or not fecha_fin:
        return JsonResponse({"error": "Fechas de inicio y fin son requeridas"}, status=400)
    
    try:
        fecha_inicio = parse_date(fecha_inicio)
        fecha_fin = parse_date(fecha_fin)
        if not fecha_inicio or not fecha_fin:
            raise ValueError
    except ValueError:
        return JsonResponse({"error": "Formato de fecha inválido, use YYYY-MM-DD"}, status=400)
    
    if fecha_inicio > fecha_fin:
        return JsonResponse({"error": "Fecha de inicio no puede ser mayor a fecha de fin"}, status=400)

    cantidad = Parto.objects.filter(fecha__range=[fecha_inicio, fecha_fin]).count()
    return JsonResponse({"cantidad_partos": cantidad})

@csrf_exempt
def estadisticas_nacidos(request):
    fecha_inicio = request.GET.get("fecha_inicio")
    fecha_fin = request.GET.get("fecha_fin")
    
    if not fecha_inicio or not fecha_fin:
        return JsonResponse({"error": "Fechas de inicio y fin son requeridas"}, status=400)
    
    # Convertir a date
    try:
        fecha_inicio = parse_date(fecha_inicio)
        fecha_fin = parse_date(fecha_fin)
        if not fecha_inicio or not fecha_fin:
            raise ValueError
    except ValueError:
        return JsonResponse({"error": "Formato de fecha inválido, use YYYY-MM-DD"}, status=400)
    
    if fecha_inicio > fecha_fin:
        return JsonResponse({"error": "Fecha de inicio no puede ser mayor a fecha de fin"}, status=400)
    
    # Filtrar recién nacidos por fecha del parto
    nacidos = RecienNacido.objects.filter(
        parto__fecha__range=[fecha_inicio, fecha_fin]
    ).values("sexo").annotate(cantidad=Count("id"))
    
    resultado = {item["sexo"]: item["cantidad"] for item in nacidos}
    
    return JsonResponse(resultado)

@csrf_exempt
def estadisticas_madres(request):
    fecha_inicio = request.GET.get("fecha_inicio")
    fecha_fin = request.GET.get("fecha_fin")
    
    if not fecha_inicio or not fecha_fin:
        return JsonResponse({"error": "Fechas de inicio y fin son requeridas"}, status=400)
    
    try:
        fecha_inicio = parse_date(fecha_inicio)
        fecha_fin = parse_date(fecha_fin)
        if not fecha_inicio or not fecha_fin:
            raise ValueError
    except ValueError:
        return JsonResponse({"error": "Formato de fecha inválido, use YYYY-MM-DD"}, status=400)
    
    if fecha_inicio > fecha_fin:
        return JsonResponse({"error": "Fecha de inicio no puede ser mayor a fecha de fin"}, status=400)
    

    madres = Madre.objects.filter(partos__fecha__range=[fecha_inicio, fecha_fin]).distinct()
    
    conteo = {"<20": 0, "20s": 0, "30s": 0, "40+": 0}
    for madre in madres:
        if madre.edad < 20:
            conteo["<20"] += 1
        elif 20 <= madre.edad < 30:
            conteo["20s"] += 1
        elif 30 <= madre.edad < 40:
            conteo["30s"] += 1
        else:
            conteo["40+"] += 1
    
    return JsonResponse(conteo)



