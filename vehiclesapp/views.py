from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from .models import Vehicle
from .forms import VehicleForm

def create_view(request):
    print(f"=== Método recibido: {request.method} ===")
    
    if request.method == 'POST':
        print("Datos POST recibidos:", dict(request.POST))
        form = VehicleForm(request.POST)
        
        print("¿Formulario válido?:", form.is_valid())
        
        if form.is_valid():
            nuevo_vehiculo = form.save()
            print(f"✓ Vehículo guardado: {nuevo_vehiculo}")
            print(f"✓ ID: {nuevo_vehiculo.id}")
            return redirect('list_view')
        else:
            print("✗ ERRORES DEL FORMULARIO:")
            print(form.errors)
            print("✗ Errores por campo:")
            for field, errors in form.errors.items():
                print(f"  - {field}: {errors}")
    else:
        form = VehicleForm()
    
    return render(request, "create_view.html", {'form': form})

def list_view(request):
    context = {}
    context['dataset'] = Vehicle.objects.all()
    return render(request, "list_view.html", context)

def update_view(request, id):
    context = {}
    obj = get_object_or_404(Vehicle, id=id)
    form = VehicleForm(request.POST or None, instance=obj)
    
    if form.is_valid():
        form.save()
        return redirect('list_view')
    
    context['form'] = form
    return render(request, "update_view.html", context)

def delete_view(request, id):
    context = {}
    obj = get_object_or_404(Vehicle, id=id)
    
    if request.method == "POST":
        obj.delete()
        return redirect('list_view')
    
    context['object'] = obj
    return render(request, "delete_view.html", context)

def hello_world(request):
    return render(request, "hello_world.html", {})