from django.db import models
# importing from package django.db from models module
# In Python, a package is basically a folder that contains modules (and possibly subpackages) along with a special file called __init__.py.
# module A single Python file: math.py or models.py Can contain functions, classes, variables

# Create your models here.

# create a class that inherties the Model class that is aprt of the models module
# look at this to see the field types: https://docs.djangoproject.com/en/6.0/ref/models/fields/#field-types
# CharField is a class inside django.db.models

# when you inherit from models.Model in reads all the class and creates db columns based on those fields adds useful methods
# dgango automatically creates a primary key named id but if we don't want it we can create our own


class Promotion(models.Model):
    description = models.CharField(max_length=255)


class Collection(models.Model):
    title = models.CharField(max_length=255)
    featured_product = models.ForeignKey(
        # we need to do this because of circular dependency it will create in product a field called collection but it already has one so this tells it not do create the reverse and then we don't get an error
        'Product', on_delete=models.SET_NULL, null=True, related_name='+')


class Product(models.Model):
    # optionally set the primary key to what I want instead of id
    # sku = models.CharField(max_length=10, primary_key=True)
    # uppercase because it is a constant also tuple which is like an array but can't be changed.
    MEMBERSHIP_BRONZE = 'B'
    MEMBERSHIP_SILVER = 'S'
    MEMBERSHIP_GOLD = 'G'
    MEMBERSHIP_CHOICES = [(MEMBERSHIP_BRONZE, 'Bronze'),
                          (MEMBERSHIP_SILVER, 'Silver'), (MEMBERSHIP_GOLD, 'Gold')]

    title = models.CharField(max_length=255)  # carchar 255
    description = models.TextField()
    # should always use for money - float has rounding issues
    price = models.DecimalField(
        max_digits=6, decimal_places=2)  # max is 9999.99
    inventory = models.IntegerField()
    last_update = models.DateTimeField(auto_now=True)  # optional
    membership = models.CharField(
        max_length=1, choices=MEMBERSHIP_CHOICES, default=MEMBERSHIP_BRONZE)
    # gives a field only certain choices and can't be others
    collection = models.ForeignKey(
        # one to many each order belongs to one customer
        Collection, on_delete=models.PROTECT)
    # the reverse class will be applied automatically for this many to many relationship
    # don't need to supply this but can and then the table will have this field
    promotions = models.ManyToManyField(Promotion, related_name='products')


class Customer(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=255)
    birth_date = models.DateField(null=True)


class Order(models.Model):
    PAYMENT_STATUS = [('P', 'Pending'), ('C', 'Complete'), ('F', 'Failed')]
    # only the first time not when updated
    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(
        max_length=1, choices=PAYMENT_STATUS, default='P')
    customer = models.ForeignKey(
        # one to many each order belongs to one customer
        Customer, on_delete=models.PROTECT)

# customer has an address so it needs to exist first

# cascade when we delete parent will also delete, could do SET_NULL if that field accepted null values, SET_DEFAULT, PROTECT don't allow deletion
# if we delete a customer the address will also get deleted


class Address(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    customer = models.ForeignKey(
        Customer, on_delete=models.CASCADE)  # one to many

   # customer = models.OneToOneField(  if a customer can only have one address
    # this becomes the primary key and ensures that each address can belong to one customer, we don't need to do the reverse in customer because janglo does this for us already
    #    Customer, on_delete=models.CASCADE, primary_key=True)


class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

# because this needs quanity we create the middle table ourselves


class CartItem(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE)
    cart = models.ForeignKey(
        Cart, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()

# because this needs quanity we create the middle table ourselves


class OrderItem(models.Model):
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)
    product = models.ForeignKey(
        Product, on_delete=models.PROTECT)
    order = models.ForeignKey(
        Order, on_delete=models.PROTECT)
