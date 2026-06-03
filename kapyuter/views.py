from django.shortcuts import render, redirect, get_object_or_404
from .models import Computer


def computer_list(request):
    computers = Computer.objects.all().order_by('-id')
    return render(request, 'computer_list.html', {'computers': computers})


def computer_detail(request, pk):
    computer = get_object_or_404(Computer, pk=pk)
    return render(request, 'computer_detail.html', {'computer': computer})


def computer_create(request):
    if request.method == 'POST':
        Computer.objects.create(
            name=request.POST.get('name'),
            brand=request.POST.get('brand'),
            price=request.POST.get('price'),
            description=request.POST.get('description'),
        )
        return redirect('computer-list')

    return render(request, 'computer_create.html')


# Create your views here.
