import pytest
from decimal import Decimal
from backend.models import Category, Product

@pytest.mark.django_db
def test_product_creation_and_indexed_lookup():
    cat = Category.objects.create(name="Electronics", slug="electronics")
    Product.objects.create(
        category=cat, sku="SKU-1001", title="Wireless Router", price=Decimal("2499.00"), stock=25
    )
    active_items = Product.objects.select_related("category").filter(category=cat, is_active=True)
    assert active_items.count() == 1
    assert active_items.first().sku == "SKU-1001"
