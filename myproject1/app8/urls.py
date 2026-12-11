from django.urls import path
from .import views
urlpatterns = [
    path('',views.home,name='home'),
    path('user_list/',views.user_list,name='user_list'),
    path('deliveryperson_list/',views.deliveryperson_list,name='deliveryperson_list'),
    path('restaurant_list/',views.restaurant_list,name='restaurant_list'),          
    path('menuitem_list/',views.menuitem_list,name='menuitem_list'),
    path('order_list/',views.order_list,name='order_list'), 
    path('orderitem_list/',views.orderitem_list,name='orderitem_list'),
    path('payment_list/',views.payment_list,name='payment_list'),
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('delivery_dashboard/',views.delivery_dashboard,name='delivery_dashboard'),
    path('restaurant_dashboard/',views.restaurant_dashboard,name='restaurant_dashboard'),
    path('customer_dashboard/',views.customer_dashboard,name='customer_dashboard'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('signup/',views.signup_view,name='signup'),
    ]