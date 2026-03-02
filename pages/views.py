from django.shortcuts import render, redirect
from django.views import View
from .utils import ImageLocalStorage  

class CartView(View):
    template_name = 'cart/index.html'

    def get(self, request):
        products = {}
        products[121] = {'name': 'Tv samsung', 'price': '1000'}
        products[11] = {'name': 'Iphone', 'price': '2000'}

        cart_products = {}
        cart_product_data = request.session.get('cart_product_data', {})

        for key, product in products.items():
            if str(key) in cart_product_data.keys():
                cart_products[key] = product

        total = 0
        for key, product in cart_products.items():
            total += int(product['price'])

        view_data = {
            'title': 'Cart - Online Store',
            'subtitle': 'Shopping Cart',
            'products': products,
            'cart_products': cart_products,
            'total': total
        }

        return render(request, self.template_name, view_data)

    def post(self, request, product_id):
        cart_product_data = request.session.get('cart_product_data', {})
        cart_product_data[str(product_id)] = str(product_id)
        request.session['cart_product_data'] = cart_product_data

        return redirect('cart_index')


class CartRemoveAllView(View):
    def post(self, request):
        if 'cart_product_data' in request.session:
            del request.session['cart_product_data']

        return redirect('cart_index')


def ImageViewFactory(image_storage):
    class ImageView(View):
        template_name = 'images/index.html'

        def get(self, request):
            image_url = request.session.get('image_url', '')
            return render(request, self.template_name, {'image_url': image_url})

        def post(self, request):
            uploaded_file = request.FILES.get('profile_image')

            if uploaded_file:
                image_url = image_storage.save(
                    uploaded_file,
                    uploaded_file.name
                )
                request.session['image_url'] = image_url

            return redirect('image_index')

    return ImageView