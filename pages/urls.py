from django.urls import path
from .views import CartView, CartRemoveAllView
from .views import ImageViewFactory
from .utils import ImageLocalStorage

urlpatterns = [
    path('cart/', CartView.as_view(), name='cart_index'),
    path('cart/add/<str:product_id>', CartView.as_view(), name='cart_add'),
    path('cart/removeAll', CartRemoveAllView.as_view(), name='cart_removeAll'),
    path('image/', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_index'),
path('image/save', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_save'),
]
