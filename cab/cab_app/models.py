from django.db import models

class Bus(models.Model):
    name = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    total_seats = models.IntegerField()
    cab_image = models.ImageField(upload_to='cabs/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.source} → {self.destination})"

class Booking(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    passenger_name = models.CharField(max_length=100)
    passenger_mobile = models.CharField(max_length=15)
    seats_booked = models.IntegerField()
    booking_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.passenger_name} - {self.bus.name}"


from django.db import models

class CAB(models.Model):
    name = models.CharField(max_length=100)
    cab_image = models.ImageField(upload_to='cabs/', blank=True, null=True)
    cab_type = models.CharField(max_length=50)  # AC or Non-AC
    deparature = models.CharField(max_length=50)  # Morning/Afternoon/Night/Any
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    total_seats = models.IntegerField()
    peak_time = models.CharField(max_length=100)
    date = models.DateField()
    grand_prize = models.CharField(max_length=100)

    # Seat fields
    f1_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    f1_gst = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    f1_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    l1_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    l1_gst = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    l1_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    l2_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    l2_gst = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    l2_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    l3_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    l3_gst = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    l3_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    m1_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    m1_gst = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    m1_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    m2_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    m2_gst = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    m2_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    m3_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    m3_gst = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    m3_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return self.name


class Login(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    utype=models.CharField(max_length=50)


class Pasenger_info(models.Model):
    contact_email = models.CharField(max_length=100)
    contact_phone = models.CharField(max_length=50)  # AC or Non-AC
    source = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)# Morning/Afternoon/Night/Any
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender =  models.CharField(max_length=100)
    age =  models.CharField(max_length=100)
    seat =  models.CharField(max_length=100)
    amount =  models.CharField(max_length=100)
    price =  models.CharField(max_length=100)
    gst_number =  models.CharField(max_length=100)
    gst_state =  models.CharField(max_length=100)
    gst_company =  models.CharField(max_length=100)
    total_price =  models.CharField(max_length=100)
    cab_type =  models.CharField(max_length=100)

from django.db import models
from django.utils import timezone

class CaptchaAttempt(models.Model):
    phone = models.CharField(max_length=15)  # +91XXXXXXXXXX
    email = models.CharField(max_length=15)  # +91XXXXXXXXXX
    captcha_text = models.CharField(max_length=10)  # what user entered
    is_success = models.BooleanField(default=False)  # whether it matched
    ip_address = models.GenericIPAddressField(null=True, blank=True)  # optional
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        status = "✅ Success" if self.is_success else "❌ Failed"
        return f"{self.phone} - {status} @ {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"


class UserDetail(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=[("Male", "Male"), ("Female", "Female")])
    dob = models.DateField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"



from django.db import models

class CabDriver(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    gender = models.CharField(max_length=10, choices=[("Male","Male"),("Female","Female"),("Other","Other")])
    dob = models.DateField(blank=True, null=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    aadhar_number = models.CharField(max_length=12, unique=True)
    license_number = models.CharField(max_length=50, unique=True)
    cab_number = models.CharField(max_length=50, unique=True)
    address = models.TextField(blank=True, null=True)

    # New fields
    photo = models.ImageField(upload_to="drivers/photos/", blank=True, null=True)
    license_document = models.FileField(upload_to="drivers/licenses/", blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.cab_number})"
