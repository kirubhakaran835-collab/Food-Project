from decimal import Decimal, InvalidOperation
from django.db import transaction
from django.db.models import Q
from django.contrib import messages
from django.shortcuts import render, redirect

from .models import (
    User,
    deliveryperson,
    restaurant,
    menuitem,
    order,
    orderitem,
    payment,
)


def _get_current_user(request):
    role = request.session.get('role')
    user_id = request.session.get('user_id')
    if not role or not user_id:
        return None

    if role in {'customer', 'admin', 'restaurant'}:
        try:
            return User.objects.get(user_id=user_id)
        except User.DoesNotExist:
            return None

    if role == 'delivery':
        try:
            return deliveryperson.objects.get(deliveryperson_id=user_id)
        except deliveryperson.DoesNotExist:
            return None

    return None


def _redirect_by_role(role):
    if role == 'admin':
        return redirect('admin_dashboard')
    if role == 'delivery':
        return redirect('delivery_dashboard')
    if role == 'restaurant':
        return redirect('restaurant_dashboard')
    return redirect('customer_dashboard')


def home(request):
    user = _get_current_user(request)
    if user:
        return _redirect_by_role(request.session.get('role'))
    return render(request, 'home.html')


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = User.objects.filter(user_name=username, user_password=password).first()
        if user:
            request.session['user_id'] = user.user_id
            request.session['role'] = user.role
            request.session['display_name'] = user.name
            return _redirect_by_role(user.role)

        delivery_user = (
            deliveryperson.objects.filter(email=username, password=password).first()
            or deliveryperson.objects.filter(name=username, password=password).first()
        )

        if delivery_user:
            request.session['user_id'] = delivery_user.deliveryperson_id
            request.session['role'] = 'delivery'
            request.session['display_name'] = delivery_user.name
            return _redirect_by_role('delivery')

        error = 'Invalid username or password.'

    return render(request, 'login.html', {'error': error})


def logout_view(request):
    request.session.flush()
    return redirect('login')


def signup_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        role = request.POST.get('role', 'customer')
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        if password != password2:
            error = 'Passwords do not match.'
        elif not username or not email or not password:
            error = 'Please fill in all required fields.'
        elif User.objects.filter(Q(user_name=username) | Q(email=email)).exists():
            error = 'A customer or restaurant account already exists with this username or email.'
        elif role == 'delivery' and deliveryperson.objects.filter(email=email).exists():
            error = 'A delivery person already exists with this email.'
        else:
            if role == 'delivery':
                deliveryperson.objects.create(
                    name=name,
                    password=password,
                    phone=phone,
                    email=email,
                )
            else:
                created_user = User.objects.create(
                    user_name=username,
                    user_password=password,
                    name=name,
                    email=email,
                    phone=phone,
                    address=address,
                    role=role,
                )
                if role == 'restaurant':
                    restaurant.objects.create(name=name, location=address)

            return redirect('login')

    return render(request, 'signup.html', {'error': error})


def user_list(request):
    users = User.objects.all()
    return render(request, 'userlist.html', {'users': users})


def deliveryperson_list(request):
    deliverypersons = deliveryperson.objects.all()
    return render(request, 'deliverypersons.html', {'deliverypersons': deliverypersons})


def restaurant_list(request):
    restaurants = restaurant.objects.all()
    return render(request, 'restaurantslist.html', {'restaurants': restaurants})


def menuitem_list(request):
    user = _get_current_user(request)
    if not user:
        return redirect('login')

    if request.method == 'POST':
        if request.session.get('role') == 'admin' and 'delete_menuitem' in request.POST:
            item_id = request.POST.get('item_id')
            menuitem.objects.filter(item_id=item_id).delete()
            messages.success(request, 'Menu item deleted successfully.')
            return redirect('menuitem_list')
        else:
            messages.error(request, 'You do not have permission to delete menu items.')
            return redirect('menuitem_list')

    query = request.GET.get('q', '').strip()
    items = menuitem.objects.all()
    if query:
        items = items.filter(Q(name__icontains=query) | Q(restaurant__name__icontains=query))
    return render(request, 'menuitemslist.html', {'menuitems': items, 'query': query, 'user': user})


def order_list(request):
    orders = order.objects.select_related('user', 'restaurant_id').all()
    return render(request, 'orderslist.html', {'orders': orders})


def orderitem_list(request):
    orderitems = orderitem.objects.select_related('order', 'item__restaurant').all()
    return render(request, 'ordersitemlist.html', {'orderitems': orderitems})


def payment_list(request):
    payments = payment.objects.select_related('order', 'order__user', 'order__restaurant_id').all()
    return render(request, 'paymentslist.html', {'payments': payments})


def admin_dashboard(request):
    success = None
    error = None

    if request.method == 'POST':
        if 'add_restaurant' in request.POST:
            restaurant_name = request.POST.get('restaurant_name', '').strip()
            restaurant_location = request.POST.get('restaurant_location', '').strip()
            restaurant_image = request.FILES.get('restaurant_image')
            if restaurant_name and restaurant_location:
                restaurant.objects.create(
                    name=restaurant_name,
                    location=restaurant_location,
                )
                success = 'Restaurant added successfully.'
            else:
                error = 'Restaurant name and location are required.'

        if 'add_menuitem' in request.POST:
            menuitem_restaurant_id = request.POST.get('menuitem_restaurant')
            menuitem_name = request.POST.get('menuitem_name', '').strip()
            menuitem_price = request.POST.get('menuitem_price')
            menuitem_image = request.FILES.get('menuitem_image')
            if menuitem_restaurant_id and menuitem_name and menuitem_price:
                selected_restaurant = restaurant.objects.filter(restaurant_id=menuitem_restaurant_id).first()
                if selected_restaurant:
                    try:
                        with transaction.atomic():
                            menuitem.objects.create(
                                restaurant=selected_restaurant,
                                name=menuitem_name,
                                price=menuitem_price,
                                image=menuitem_image,
                            )
                        success = 'Menu item added successfully.'
                    except Exception:
                        error = 'Unable to add menu item. Please check the values.'
                else:
                    error = 'Selected restaurant was not found.'
            else:
                error = 'Restaurant, menu item name, and price are required.'

    context = {
        'users_count': User.objects.filter(role='customer').count(),
        'restaurants_count': restaurant.objects.count(),
        'menuitems_count': menuitem.objects.count(),
        'orders_count': order.objects.count(),
        'deliverypersons_count': deliveryperson.objects.count(),
        'payments_count': payment.objects.count(),
        'restaurants': restaurant.objects.all(),
        'menuitems': menuitem.objects.select_related('restaurant').all(),
        'success': success,
        'error': error,
    }
    return render(request, 'admin_dashboard.html', context)


def delivery_dashboard(request):
    context = {
        'deliverypersons_count': deliveryperson.objects.count(),
        'orders_count': order.objects.count(),
        'deliverypersons': deliveryperson.objects.all(),
        'orders': order.objects.select_related('user', 'restaurant_id').all(),
    }
    return render(request, 'delivery_dashboard.html', context)


def restaurant_dashboard(request):
    context = {
        'restaurants_count': restaurant.objects.count(),
        'menuitems_count': menuitem.objects.count(),
        'restaurants': restaurant.objects.all(),
        'menuitems': menuitem.objects.select_related('restaurant').all(),
    }

    if request.method == 'POST':
        if 'add_restaurant' in request.POST:
            restaurant_name = request.POST.get('restaurant_name', '').strip()
            restaurant_location = request.POST.get('restaurant_location', '').strip()
            if restaurant_name and restaurant_location:
                restaurant.objects.create(
                    name=restaurant_name,
                    location=restaurant_location,
                )
                messages.success(request, 'Restaurant added successfully.')
            else:
                messages.error(request, 'Restaurant name and location are required.')
            return redirect('restaurant_dashboard')

        if 'add_menuitem' in request.POST:
            menuitem_restaurant_id = request.POST.get('menuitem_restaurant')
            menuitem_name = request.POST.get('menuitem_name', '').strip()
            menuitem_price = request.POST.get('menuitem_price')
            menuitem_image = request.FILES.get('menuitem_image')
            if menuitem_restaurant_id and menuitem_name and menuitem_price:
                selected_restaurant = restaurant.objects.filter(restaurant_id=menuitem_restaurant_id).first()
                if selected_restaurant:
                    menuitem.objects.create(
                        restaurant=selected_restaurant,
                        name=menuitem_name,
                        price=menuitem_price,
                        image=menuitem_image,
                    )
                    messages.success(request, 'Menu item added successfully.')
                else:
                    messages.error(request, 'Selected restaurant was not found.')
            else:
                messages.error(request, 'Restaurant, menu item name, and price are required.')
            return redirect('restaurant_dashboard')

        if 'delete_restaurant' in request.POST:
            restaurant_id = request.POST.get('restaurant_id')
            restaurant.objects.filter(restaurant_id=restaurant_id).delete()
            messages.success(request, 'Restaurant deleted successfully.')
            return redirect('restaurant_dashboard')

        if 'delete_menuitem' in request.POST:
            item_id = request.POST.get('item_id')
            menuitem.objects.filter(item_id=item_id).delete()
            messages.success(request, 'Menu item deleted successfully.')
            return redirect('restaurant_dashboard')

    return render(request, 'restaurant_dashboard.html', context)


def customer_dashboard(request):
    user = _get_current_user(request)
    if not user or request.session.get('role') != 'customer':
        return redirect('login')

    success = None
    error = None
    order_location = user.address

    selected_menuitem_id = ''
    if request.method == 'POST':
        menuitem_id = request.POST.get('menuitem')
        selected_menuitem_id = menuitem_id or ''
        quantity = request.POST.get('quantity')
        order_location = request.POST.get('location', '').strip()

        if not menuitem_id or not quantity or not order_location:
            error = 'Please select an item, quantity, and location.'
        else:
            try:
                quantity_decimal = Decimal(quantity)
                if quantity_decimal <= 0:
                    raise InvalidOperation
                selected_item = menuitem.objects.get(item_id=menuitem_id)
                with transaction.atomic():
                    new_order = order.objects.create(
                        user=user,
                        restaurant_id=selected_item.restaurant,
                        location=order_location,
                    )
                    orderitem.objects.create(
                        order=new_order,
                        item=selected_item,
                        quantity=quantity_decimal,
                    )
                    payment.objects.create(
                        order=new_order,
                        amount=selected_item.price * quantity_decimal,
                        location=order_location,
                    )
                success = 'Your order has been placed successfully.'
            except menuitem.DoesNotExist:
                error = 'Selected menu item was not found.'
            except (InvalidOperation, ValueError):
                error = 'Quantity must be a valid positive number.'

    orders = order.objects.filter(user=user).select_related('user', 'restaurant_id').order_by('-order_date')
    context = {
        'current_user': user,
        'restaurants': restaurant.objects.all(),
        'menu_items': menuitem.objects.select_related('restaurant').all(),
        'orders': orders,
        'orders_count': orders.count(),
        'success': success,
        'error': error,
        'order_location': order_location,
        'selected_menuitem_id': selected_menuitem_id,
    }
    
    return render(request, 'customer_dashboard.html', context)
