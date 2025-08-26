from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MenuViewSet, OrderViewSet, PaymentViewSet

router = DefaultRouter()
router.register(r'menu', MenuViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
