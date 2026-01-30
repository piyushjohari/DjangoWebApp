from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Item
from .forms import ItemForm
# Create your views here.


def index(request):
    items_list = Item.objects.all()
    # return HttpResponse(items_list)
    context = {
        "items_list": items_list
    }
    return render(request, "myapp/index.html", context)

def item(request):
    return HttpResponse("This is an item!")

@login_required(login_url="login")
def details(request, id):
    item = Item.objects.get(id=id)
    context = {
        "item":item,
    }
    return render(request, "myapp/details.html", context)

@login_required
def add_item(request):
    form = ItemForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("index")
    return render(request, "myapp/add_item.html", {"form": form})

@login_required(login_url="login")
def delete_item(request, id):
    item = get_object_or_404(Item, id=id)
    if request.method == "POST":
        item.delete()
        return redirect("index")
    return render(request, "myapp/delete_item.html", {"item": item})

@login_required(login_url="login")
def update_item(request, id):
    item = get_object_or_404(Item, id=id)
    form = ItemForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("index")
    return render(request, "myapp/update_item.html", {"form": form, "item": item})