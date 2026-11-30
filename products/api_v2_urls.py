from rest_framework.routers import DefaultRouter
from .api_viewsets import ProductViewSet

router = DefaultRouter()

router.register(
    "products",
    ProductViewSet,
    basename="product"
)

urlpatterns = router.urls