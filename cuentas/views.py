
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegistroForm


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('lista_cultivos')
    else:
        form = RegistroForm()

    return render(request, 'cuentas/registro.html', {
        'form': form
    })
