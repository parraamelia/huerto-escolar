
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Cultivo
from .forms import CultivoForm


def inicio(request):
    return render(request, 'cultivos/inicio.html')


@login_required
def lista_cultivos(request):
    cultivos = Cultivo.objects.filter(propietario=request.user)

    return render(request, 'cultivos/lista.html', {
        'cultivos': cultivos
    })


@login_required
def detalle_cultivo(request, pk):
    cultivo = get_object_or_404(
        Cultivo,
        pk=pk,
        propietario=request.user
    )

    return render(request, 'cultivos/detalle.html', {
        'cultivo': cultivo
    })


@login_required
def crear_cultivo(request):
    if request.method == 'POST':
        form = CultivoForm(request.POST)

        if form.is_valid():
            cultivo = form.save(commit=False)
            cultivo.propietario = request.user
            cultivo.save()

            return redirect('lista_cultivos')
    else:
        form = CultivoForm()

    return render(request, 'cultivos/crear.html', {
        'form': form
    })
