from rest_framework import viewsets
from .models import Menu, Order, Payment
from .serializers import MenuSerializer, OrderSerializer, PaymentSerializer
from .permissions import MenuPermission, OrderPermission, PaymentPermission


class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [MenuPermission]


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [OrderPermission]


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [PaymentPermission]

