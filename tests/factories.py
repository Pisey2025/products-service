from factory import Factory, Faker
from service.models import Product

class ProductFactory(Factory):
    class Meta:
        model = Product

    name = Faker("word")
    category = Faker("word")
    price = Faker("pyfloat", positive=True)
    available = Faker("boolean")
