"""
URL configuration for cab project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.template.context_processors import static
from django.urls import path

from cab_app import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path("", views.index, name="index"),
    path("admin_home", views.admin_home, name="admin_home"),
    path("userlogin", views.userlogin, name="userlogin"),
    path("available_cabs", views.available_cabs, name="available_cabs"),
    path("view_seats", views.view_seats, name="view_seats"),
    path("home", views.home, name="home"),
    path('book/<int:bus_id>/', views.book_bus, name='book_bus'),
    path('admin_home', views.admin_home, name='admin_home'),
    path('save_cab/', views.save_cab, name='save_cab'),
    path('book_bus/', views.book_bus, name='book_bus'),
path('bookings/', views.booking_list, name='booking_list'),
path('passenger_info/', views.passenger_info, name='passenger_info'),
path('customer_info_final/', views.customer_info_final, name='customer_info_final'),
path('payment_page/', views.payment_page, name='payment_page'),

path('set_peak/<int:bus_id>/', views.set_peak, name='set_peak'),
path('captcha_form', views.captcha_form, name='captcha_form'),
    path('captcha-image/', views.captcha_image, name='captcha_image'),
    path('validate-captcha/', views.validate_captcha, name='validate_captcha'),
                  path('verify-otp/', views.verify_otp, name='verify_otp'),
                  path('resend-otp/', views.resend_otp, name='resend_otp'),
                  path("save-user-details/", views.save_user_details, name="save_user_details"),
                path("add_driver/", views.add_driver, name="add_driver"),
                  path("save_driver_details/", views.save_driver_details, name="save_driver_details"),
                  path("drivers/", views.driver_list, name="driver_list"),
                  path("main_index/", views.main_index, name="main_index"),
                  path("seat/<int:bus_id>/", views.view_seat, name="view_seat")

              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)