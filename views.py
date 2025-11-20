from django.shortcuts import render, redirect
from .models import Product, Category
from django.http import HttpResponse


def add_product(request):
    if request.method == 'POST':
        # Get data from form
        name = request.POST.get('name')
        category_id = request.POST.get('category')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        # Create product
        try:
            category = Category.objects.get(id=category_id)
            product = Product.objects.create(
                name=name,
                category=category,
                price=price,
                description=description,
                image=image
            )
            return redirect('product_list')
        except Category.DoesNotExist:
            return HttpResponse("Category not found", status=400)

    # For GET request, show form with categories
    categories = Category.objects.all()
    return render(request, 'products/add_product.html', {'categories': categories})


def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'products/product_list.html', {'products': products})


def product_detail(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        return render(request, 'products/product_detail.html', {'product': product})
    except Product.DoesNotExist:
        return HttpResponse("Product not found", status=404)