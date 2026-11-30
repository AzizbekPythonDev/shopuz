# from rest_framework.decorators import (
#     api_view,
#     parser_classes,
#     permission_classes
# )
# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework.parsers import (
#     JSONParser,
#     MultiPartParser,
#     FormParser
# )
# from rest_framework.permissions import IsAuthenticatedOrReadOnly
# from rest_framework.exceptions import PermissionDenied
# from django.shortcuts import get_object_or_404

# from .models import Product
# from .serializers import ProductSerializer
# from .permissions import IsProductOwnerOrReadOnly


# # Mahsulotlar ro'yxati va yangi mahsulot
# @api_view(["GET", "POST"])
# @parser_classes([JSONParser, MultiPartParser, FormParser])
# @permission_classes([IsAuthenticatedOrReadOnly])
# def product_api_list(request):

#     if request.method == "GET":
#         products = Product.objects.filter(is_active=True)
#         serializer = ProductSerializer(products, many=True)
#         return Response(serializer.data)

#     serializer = ProductSerializer(data=request.data)

#     if serializer.is_valid():
#         serializer.save(created_by=request.user)

#         return Response(
#             serializer.data,
#             status=status.HTTP_201_CREATED
#         )

#     return Response(
#         serializer.errors,
#         status=status.HTTP_400_BAD_REQUEST
#     )


# # Bitta mahsulot bilan ishlash
# @api_view(["GET", "PUT", "PATCH", "DELETE"])
# @parser_classes([JSONParser, MultiPartParser, FormParser])
# @permission_classes([IsAuthenticatedOrReadOnly])
# def product_api_detail(request, pk):

#     product = get_object_or_404(Product, pk=pk)

#     # Mahsulot egasini tekshirish
#     permission = IsProductOwnerOrReadOnly()
#     if not permission.has_object_permission(request, None, product):
#         raise PermissionDenied(
#             "Bu mahsulotni o'zgartirishga ruxsatingiz yo'q."
#         )

#     if request.method == "GET":
#         serializer = ProductSerializer(product)
#         return Response(serializer.data)

#     elif request.method == "PUT":
#         serializer = ProductSerializer(
#             product,
#             data=request.data
#         )

#     elif request.method == "PATCH":
#         serializer = ProductSerializer(
#             product,
#             data=request.data,
#             partial=True
#         )

#     elif request.method == "DELETE":
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)

#     return Response(
#         serializer.errors,
#         status=status.HTTP_400_BAD_REQUEST
#     )

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Product
from .serializers import ProductSerializer
from .permissions import IsProductOwnerOrReadOnly

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .pagination import ProductPagination


class ProductViewSet(ModelViewSet):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsProductOwnerOrReadOnly,
    ]

    def get_queryset(self):
        return Product.objects.filter(is_active=True)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_fields = ["category", "is_active"]

    search_fields = ["name", "description"]

    ordering_fields = ["price", "created_at"]

    ordering = ["-created_at"]

    pagination_class = ProductPagination