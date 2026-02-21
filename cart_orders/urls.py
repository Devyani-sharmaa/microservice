from django.urls import path
from .views import (
    AddToCartView,
    RemoveFromCartView,
    ViewCartView,
    CreateOrderView,
    OrderListView
)

urlpatterns = [
    path('cart/add/', AddToCartView.as_view()),
    path('cart/remove/', RemoveFromCartView.as_view()),
    path('cart/', ViewCartView.as_view()),
    path('order/create/', CreateOrderView.as_view()),
    path('orders/', OrderListView.as_view()),
]