import uuid

from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.views import redirect_to_login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F

from .forms import ReservaForm, RegistroForm
from .models import Comic, Editorial, Reserva


def catalogo(request):
    comics = Comic.objects.filter(disponible=True)

    busqueda = request.GET.get('q', '')
    editorial_id = request.GET.get('editorial', '')

    if busqueda:
        comics = comics.filter(titulo__icontains=busqueda)

    if editorial_id:
        comics = comics.filter(editorial_id=editorial_id)

    editoriales = Editorial.objects.all()

    return render(
        request,
        'comics/catalogo.html',
        {
            'comics': comics,
            'editoriales': editoriales,
            'busqueda': busqueda,
            'editorial_seleccionada': editorial_id,
        }
    )


def detalle_comic(request, comic_id):
    comic = get_object_or_404(
        Comic,
        id=comic_id,
        disponible=True
    )

    if request.method == 'POST':

        if not request.user.is_authenticated:
            return redirect_to_login(request.path)

        formulario = ReservaForm(request.POST)

        if formulario.is_valid():
            cantidad = formulario.cleaned_data['cantidad']

            with transaction.atomic():
                actualizados = Comic.objects.filter(
                    id=comic.id,
                    disponible=True,
                    stock__gte=cantidad
                ).update(stock=F('stock') - cantidad)

                if actualizados:
                    reserva = formulario.save(commit=False)

                    reserva.usuario = request.user
                    reserva.nombre = (
                        request.user.first_name
                        or request.user.username
                    )
                    reserva.email = request.user.email
                    reserva.comic = comic
                    reserva.codigo = uuid.uuid4().hex[:10].upper()

                    reserva.save()

                    return redirect(
                        'comprobante',
                        codigo=reserva.codigo
                    )

            comic.refresh_from_db()

            formulario.add_error(
                'cantidad',
                f'Solo hay {comic.stock} unidades disponibles.'
            )

    else:
        formulario = ReservaForm()

    return render(
        request,
        'comics/detalle.html',
        {
            'comic': comic,
            'formulario': formulario,
        }
    )


@login_required
def comprobante(request, codigo):
    reserva = get_object_or_404(
        Reserva,
        codigo=codigo,
        usuario=request.user
    )

    total = reserva.comic.precio * reserva.cantidad

    return render(
        request,
        'comics/comprobante.html',
        {
            'reserva': reserva,
            'total': total,
        }
    )


def registro(request):
    if request.method == 'POST':
        formulario = RegistroForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('catalogo')

    else:
        formulario = RegistroForm()

    return render(
        request,
        'comics/registro.html',
        {
            'formulario': formulario,
        }
    )


@login_required
def mis_reservas(request):
    reservas = Reserva.objects.filter(
        usuario=request.user
    ).select_related('comic').order_by('-fecha_reserva')

    for reserva in reservas:
        reserva.total = reserva.comic.precio * reserva.cantidad

    return render(
        request,
        'comics/mis_reservas.html',
        {
            'reservas': reservas,
        }
    )