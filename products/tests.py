from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product, Category

User = get_user_model()

class ProductAPITest(APITestCase):

    def test_product_list(self):
        url = reverse("product-list")

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_product_detail_url(self):
        url = reverse("product-detail", kwargs={"pk": 3})

        response = self.client.get(url)

        self.assertIn(
            response.status_code,
            [200, 404]
        )

class ProductAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="test12345"
        )

        self.category = Category.objects.create(
            name="Telefonlar",
            slug="telefonlar"
        )

        self.client.force_authenticate(user=self.user)

    def test_create_product(self):
        url = reverse("product-list")

        image = SimpleUploadedFile(
            name="test.png",
            content=(
                b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
                b"\x00\x00\x00\x01\x00\x00\x00\x01"
                b"\x08\x02\x00\x00\x00\x90wS\xde"
                b"\x00\x00\x00\x0cIDAT\x08\xd7c\xf8"
                b"\xcf\xc0\x00\x00\x00\x03\x00\x01"
                b"\x00\x05\xfe\xd3\x8d\x00\x00\x00\x00IEND"
                b"\xaeB`\x82"
            ),
            content_type="image/png"
        )

        data = {
            "category": self.category.id,
            "name": "Redmi Note 13",
            "image": image,
            "description": "Yangi telefon",
            "price": "2500000",
            "stock_quantity": 10,
            "is_active": True
        }

        response = self.client.post(
            url,
            data,
            format="multipart"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_delete_product(self):
        product = Product.objects.create(
            category=self.category,
            name="Redmi",
            description="Test telefon",
            price="2000000",
            stock_quantity=5,
            is_active=True,
            created_by=self.user
        )

        url = reverse(
            "product-detail",
            kwargs={"pk": product.id}
        )

        response = self.client.delete(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Product.objects.filter(id=product.id).exists()
        )