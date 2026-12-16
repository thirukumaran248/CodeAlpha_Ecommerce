from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

    path('cart/', views.cart, name='cart'),

    path('checkout/', views.checkout, name='checkout'),

    path('register/',views.register,name='register'),

    path('update-cart/<int:item_id>/', views.update_cart, name='update_cart'),

    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),

    path('my-orders/', views.order_history, name='order_history'),

    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
]