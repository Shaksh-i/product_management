from django.shortcuts import render, redirect

# Hard-coded product list
products = [
    {'id': 1, 'name': 'Laptop', 'price': 1200, 'description': 'High-performance laptop'},
    {'id': 2, 'name': 'Mouse', 'price': 25, 'description': 'Wireless ergonomic mouse'},
    {'id': 3, 'name': 'Keyboard', 'price': 75, 'description': 'Mechanical gaming keyboard'},
]

def product_list(request):
    return render(request, 'myapp/product_list.html', {'products': products})

def add_product(request):
    if request.method == 'POST':
        new_id = len(products) + 1
        name = request.POST.get('name')
        price = request.POST.get('price')
        description = request.POST.get('description')
        products.append({'id': new_id, 'name': name, 'price': price, 'description': description})
        return redirect('product_list')
    return render(request, 'myapp/add_product.html')

def edit_product(request, product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if request.method == 'POST' and product:
        product['name'] = request.POST.get('name')
        product['price'] = request.POST.get('price')
        product['description'] = request.POST.get('description')
        return redirect('product_list')
    return render(request, 'myapp/edit_product.html', {'product': product})

def delete_product(request, product_id):
    global products
    products = [p for p in products if p['id'] != product_id]
    return redirect('product_list')
