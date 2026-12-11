from django.db import models


ROLE_CHOICES = [
    ('customer', 'Customer'),
    ('delivery', 'Delivery'),
    ('admin', 'Admin'),
    ('restaurant', 'Restaurant'),
]


class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=100)
    user_password = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')

    def __str__(self):
        return self.user_name


class deliveryperson(models.Model):
    deliveryperson_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class restaurant(models.Model):
    restaurant_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class menuitem(models.Model):
    item_id = models.AutoField(primary_key=True)
    restaurant = models.ForeignKey(restaurant, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='menu_images/', blank=True, null=True)

    def __str__(self):
        return self.name


class order(models.Model):
    order_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    restaurant_id = models.ForeignKey(restaurant, on_delete=models.CASCADE)
    delivery_person = models.ForeignKey(deliveryperson, on_delete=models.SET_NULL, null=True, blank=True)
    order_date = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=100)
    delivery_location = models.CharField(max_length=100, blank=True, null=True, default='Not started')

    def __str__(self):
        return f"Order {self.order_id}"


class orderitem(models.Model):
    orderitem_id = models.AutoField(primary_key=True)
    order = models.ForeignKey(order, on_delete=models.CASCADE)
    item = models.ForeignKey(menuitem, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def total_amount(self):
        return self.item.price * self.quantity

    def __str__(self):
        return f"OrderItem {self.orderitem_id}"


class payment(models.Model):
    payment_id = models.AutoField(primary_key=True)
    order = models.ForeignKey(order, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=100)

    def __str__(self):
        return f"Payment {self.payment_id}"

