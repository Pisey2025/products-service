from tests.factories import ProductFactory
from service.models import Product

def test_read_product():
    product = ProductFactory()
    product.create()
    found = Product.find_by_name(product.name)
    assert found[0].name == product.name

def test_update_product():
    product = ProductFactory()
    product.create()
    product.name = "Updated"
    product.update()
    assert Product.find_by_name("Updated")[0].name == "Updated"

def test_delete_product():
    product = ProductFactory()
    product.create()
    product.delete()
    assert len(Product.all()) == 0

def test_list_all_products():
    ProductFactory.create_batch(3)
    assert len(Product.all()) == 3
