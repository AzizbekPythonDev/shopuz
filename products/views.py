from django.shortcuts import render, redirect, get_object_or_404
from products.forms import ProductForm
from .models import Product
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied



def product_list(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'products/product_list.html', context)

@login_required
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            product = form.save(commit=False)
            product.created_by = request.user
            product.save()

            return redirect("product_list")
    else:
        form = ProductForm()

    return render(
        request,
        "products/product_form.html",
        {"form": form}
    )


@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if product.created_by != request.user:
        return redirect("product_list")

    if request.method == "POST":
        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)

    return render(
        request,
        "products/product_form.html",
        {"form": form}
    )

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if product.created_by != request.user:
        raise PermissionDenied

    if request.method == "POST":
        product.delete()
        return redirect("product_list")

    return render(
        request,
        "products/product_confirm_delete.html",
        {"product": product}
    )
