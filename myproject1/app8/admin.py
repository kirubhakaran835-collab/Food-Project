from django.contrib import admin

# Register your models here.
from .models import User,deliveryperson,restaurant,menuitem,order,orderitem,payment
admin.site.register(User)
admin.site.register(deliveryperson)
admin.site.register(restaurant)
admin.site.register(menuitem)
admin.site.register(order)
admin.site.register(orderitem)
admin.site.register(payment)