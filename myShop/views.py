from django.shortcuts import render, get_object_or_404
from .models import Product
# Create your views here.
def product_list(request):
    if request.method == 'GET':
        product = Product.objects.all().order_by('-id')
        return render(request, 'List_view.html', {'product_list': product})

def product_detail(request, id):
    if request.method == 'GET':
        product_id = get_object_or_404(Product, id = id)
        return render(request, 'Detail_view.html', {'product_id': product_id})