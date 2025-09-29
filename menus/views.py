from django.shortcuts import render, redirect, get_object_or_404
from .models import Menu
from .forms import MenuForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def listView(request):
    return render(request, 'menus/menu_list.html', {'menus': Menu.objects.all()})

@login_required
def createView(request):
    form = MenuForm(request.POST or None, request.FILES or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, 'Menu creado')
            return redirect('list')
    return render(request, 'menus/menu_form.html', {'form': form})

@login_required
def deleteView(request, id):
    menu = get_object_or_404(Menu, pk=id)
    if request.method == "POST":
        menu.delete()
        messages.success(request, 'Menu eliminado')
        return redirect('list')
    return render(request, 'menus/menu_delete.html')

def detailView(request, id):
    menu = get_object_or_404(Menu, pk=id)
    return render(request, 'menus/menu_detail.html', {'menu':menu})