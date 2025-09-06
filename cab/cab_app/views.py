from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Bus, Booking

def home(request):
    buses = CAB.objects.all()
    return render(request, 'home.html', {'buses': buses})


def save_cab(request):
    if request.method == "POST":
        # basic details
        name = request.POST.get('name')
        cab_type = request.POST.get('cab_type')
        deparature = request.POST.get('deparature')
        source = request.POST.get('source')
        destination = request.POST.get('destination')
        departure_time = request.POST.get('departure_time')
        arrival_time = request.POST.get('arrival_time')
        total_seats = request.POST.get('total_seats')
        date = request.POST.get('date')
        cab_image = request.FILES.get('cab_image')

        # seat details
        prices = {}
        for seat in ['f1', 'l1', 'l2', 'l3', 'm1', 'm2', 'm3']:
            prices[f"{seat}_amount"] = request.POST.get(f'{seat}_amount') or None
            prices[f"{seat}_gst"] = request.POST.get(f'{seat}_gst') or None
            prices[f"{seat}_price"] = request.POST.get(f'{seat}_price') or None

        # calculate grand prize (sum of all seat prices)
        grand_prize = sum(
            float(prices[f"{seat}_price"]) if prices[f"{seat}_price"] else 0
            for seat in ['f1', 'l1', 'l2', 'l3', 'm1', 'm2', 'm3']
        )

        # basic validation
        if name and source and destination and departure_time and arrival_time and total_seats:
            CAB.objects.create(
                name=name,
                cab_image=cab_image,
                cab_type=cab_type,
                deparature=deparature,
                source=source,
                destination=destination,
                departure_time=departure_time,
                arrival_time=arrival_time,
                total_seats=total_seats,
                date=date,

                f1_amount=prices['f1_amount'],
                f1_gst=prices['f1_gst'],
                f1_price=prices['f1_price'],

                l1_amount=prices['l1_amount'],
                l1_gst=prices['l1_gst'],
                l1_price=prices['l1_price'],

                l2_amount=prices['l2_amount'],
                l2_gst=prices['l2_gst'],
                l2_price=prices['l2_price'],

                l3_amount=prices['l3_amount'],
                l3_gst=prices['l3_gst'],
                l3_price=prices['l3_price'],

                m1_amount=prices['m1_amount'],
                m1_gst=prices['m1_gst'],
                m1_price=prices['m1_price'],

                m2_amount=prices['m2_amount'],
                m2_gst=prices['m2_gst'],
                m2_price=prices['m2_price'],

                m3_amount=prices['m3_amount'],
                m3_gst=prices['m3_gst'],
                m3_price=prices['m3_price'],

                grand_prize=grand_prize  # save the calculated total
            )
            messages.success(request, "✅ CAB added successfully!")
            return redirect('admin_home')
        else:
            messages.error(request, "❌ Please fill all required fields.")

    return render(request, 'admin_home.html')

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

import math
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import CAB

@csrf_exempt
def set_peak(request, bus_id):
    if request.method == "POST":
        data = json.loads(request.body)
        peak_percent = float(data.get("peak", 0))

        try:
            bus = CAB.objects.get(id=bus_id)

            # Update each seat price with rounding up
            for seat in ['f1', 'l1', 'l2', 'l3', 'm1', 'm2', 'm3']:
                price_field = f"{seat}_price"
                current_price = float(getattr(bus, price_field) or 0)
                new_price = current_price + (current_price * peak_percent / 100)
                setattr(bus, price_field, math.ceil(new_price))  # round up to nearest whole number

            # Recalculate grand_prize with rounding up
            bus.grand_prize = math.ceil(sum(
                float(getattr(bus, f"{seat}_price") or 0)
                for seat in ['f1', 'l1', 'l2', 'l3', 'm1', 'm2', 'm3']
            ))

            bus.peak_time = peak_percent  # store peak % if needed
            bus.save()

            return JsonResponse({"success": True})
        except CAB.DoesNotExist:
            return JsonResponse({"success": False, "error": "Bus not found"})

    return JsonResponse({"success": False, "error": "Invalid request"})


def book_bus(request, bus_id):
    # get the bus by id
    bus = get_object_or_404(CAB, id=bus_id)

    if request.method == 'POST':
        passenger_name = request.POST.get('passenger_name')
        passenger_mobile = request.POST.get('passenger_mobile')
        seats_booked = request.POST.get('seats_booked')

        # basic validation
        if not passenger_name or not passenger_mobile or not seats_booked:
            messages.error(request, "❌ Please fill all fields.")
        else:
            try:
                seats_booked = int(seats_booked)
            except:
                messages.error(request, "❌ Seats must be a number.")
                return render(request, 'busapp/book_bus.html', {'bus': bus})

            if seats_booked <= 0:
                messages.error(request, "❌ Please enter a valid seat count.")
            elif seats_booked > bus.total_seats:
                messages.error(request, "❌ Not enough seats available!")
            else:
                # Save booking
                Booking.objects.create(
                    bus=bus,
                    passenger_name=passenger_name,
                    passenger_mobile=passenger_mobile,
                    seats_booked=seats_booked
                )
                # Update available seats
                bus.total_seats -= seats_booked
                bus.save()
                messages.success(request, "✅ Booking successful!")
                return redirect('home')

    return render(request, 'book_bus.html', {'bus': bus})

# views.py
from django.shortcuts import render, redirect
from .models import Login,CAB

def userlogin(request):
    msg = ""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = Login.objects.get(username=username, password=password)
            if user.utype == "admin":
                # You can also set session if needed: request.session['username'] = user.username
                return redirect("admin_home")  # This should be the name of your URL
            else:
                msg = "Unauthorized user type"
        except Login.DoesNotExist:
            msg = "Invalid username or password"

    return render(request, "userlogin.html", {"msg": msg})

from django.shortcuts import render
from .models import Bus

from django.shortcuts import render
from .models import CAB

def admin_home(request):
    # Fetch all buses (you can order_by('-id') to get latest first)
    buses = CAB.objects.all().order_by('-id')[:10]  # latest 10 entries

    total_cabs = CAB.objects.count()
    return render(
        request,
        "admin_home.html",
        {"total_cabs": total_cabs, "buses": buses},
    )

  # Create this template
def index(request):
    source = request.GET.get('source', '')
    destination = request.GET.get('destination', '')
    journey_date = request.GET.get('date', '')

    sources = CAB.objects.values_list('source', flat=True).distinct()
    destinations = CAB.objects.values_list('destination', flat=True).distinct()

    buses = []
    if source and destination and journey_date:
        buses = CAB.objects.filter(
            source=source,
            destination=destination,
            date=journey_date
        )

    return render(request, "index.html", {
        "buses": buses,
        "source": source,
        "destination": destination,
        "date": journey_date,
        "sources": sources,
        "destinations": destinations,
    })


def book(request):
    return render(request, "book.html")

def admin_nav(request):
    return render(request, "admin_nav.html")  # Create this template



def available_cabs(request):
    source = request.GET.get('source', '')
    destination = request.GET.get('destination', '')
    journey_date = request.GET.get('date', '')

    # get distinct values for dropdowns
    sources = CAB.objects.values_list('source', flat=True).distinct()
    destinations = CAB.objects.values_list('destination', flat=True).distinct()

    buses = []
    if source and destination:
        buses = CAB.objects.filter(
            source=source,
            destination=destination
        )

    return render(request, "available_cabs.html", {
        "buses": buses,
        "source": source,
        "destination": destination,
        "date": journey_date,
        "sources": sources,
        "destinations": destinations,
    })


from .models import Booking

def booking_list(request):
    bookings = Booking.objects.select_related('bus').all().order_by('-booking_date')
    return render(request, 'booking_list.html', {'bookings': bookings})


def view_seats(request):
    # Get search parameters
    source_query = request.GET.get('source', '')
    destination_query = request.GET.get('destination', '')
    travel_date = request.GET.get('date', '')
    departure_time_query = request.GET.get('departure_time', '')
    cab_type_query = request.GET.get('cab_type', '')

    # Dropdown options (fixed)
    deparature_options = ["Morning", "Afternoon", "Night", "Any"]

    # Dropdowns for source/destination
    sources = CAB.objects.values_list('source', flat=True).distinct()
    destinations = CAB.objects.values_list('destination', flat=True).distinct()

    # Base queryset
    cabs = CAB.objects.all()

    # Apply filters
    if source_query:
        cabs = cabs.filter(source=source_query)
    if destination_query:
        cabs = cabs.filter(destination=destination_query)
    if travel_date:
        cabs = cabs.filter(date=travel_date)
    if departure_time_query and departure_time_query != "Any":
        cabs = cabs.filter(deparature=departure_time_query)
    if cab_type_query:
        cabs = cabs.filter(cab_type=cab_type_query)

    context = {
        'cabs': cabs,
        'sources': sources,
        'destinations': destinations,
        'deparature_options': deparature_options,
        'source_query': source_query,
        'destination_query': destination_query,
        'travel_date': travel_date,
        'departure_time_query': departure_time_query,
        'cab_type_query': cab_type_query,
    }
    return render(request, "view_seats.html", context)

# views.py
def view_seat(request, bus_id):
    bus = get_object_or_404(CAB, id=bus_id)
    seats = [
        {"name": "F1", "amount": bus.f1_amount, "gst": bus.f1_gst, "price": bus.f1_price},
        {"name": "L1", "amount": bus.l1_amount, "gst": bus.l1_gst, "price": bus.l1_price},
        {"name": "L2", "amount": bus.l2_amount, "gst": bus.l2_gst, "price": bus.l2_price},
        {"name": "L3", "amount": bus.l3_amount, "gst": bus.l3_gst, "price": bus.l3_price},
        {"name": "M1", "amount": bus.m1_amount, "gst": bus.m1_gst, "price": bus.m1_price},
        {"name": "M2", "amount": bus.m2_amount, "gst": bus.m2_gst, "price": bus.m2_price},
        {"name": "M3", "amount": bus.m3_amount, "gst": bus.m3_gst, "price": bus.m3_price},
    ]
    return render(request, "view_seat.html", {"bus": bus, "seats": seats})


# views.py
from django.shortcuts import render
from .models import CAB  # make sure your CAB model is imported
from .models import CAB
from django.shortcuts import render, redirect
from .models import CAB, Pasenger_info
from django.shortcuts import render, redirect
from .models import CAB, Pasenger_info

from django.shortcuts import render, redirect
from .models import CAB, Pasenger_info

from django.shortcuts import render, redirect
from .models import CAB, Pasenger_info

def passenger_info(request):
    if request.method == "POST":
        # Common fields from the form
        contact_email = request.POST.get("contact_email", "")
        contact_phone = request.POST.get("contact_phone", "")
        gst_number = request.POST.get("gst_number", "")
        gst_state = request.POST.get("gst_state", "")
        gst_company = request.POST.get("gst_company", "")
        total_price = request.POST.get("total_price", "")

        # ✅ Get source, destination, and cab_type from hidden inputs
        source = request.POST.get("source", "")
        destination = request.POST.get("destination", "")
        cab_type = request.POST.get("cab_type", "")

        # Get all passenger indices dynamically
        passenger_indices = []
        for key in request.POST.keys():
            if key.startswith("first_name_"):
                parts = key.split("_")
                idx = parts[-1]
                if idx not in passenger_indices:
                    passenger_indices.append(idx)

        # Loop through each passenger to create separate rows
        for idx in passenger_indices:
            first_name = request.POST.get(f"first_name_{idx}", "")
            last_name = request.POST.get(f"last_name_{idx}", "")
            gender = request.POST.get(f"gender_{idx}", "")
            age = request.POST.get(f"age_{idx}", "")
            seat = request.POST.get(f"seat_{idx}", "")
            amount = request.POST.get(f"amount_{idx}", "")
            price = request.POST.get(f"price_{idx}", "")

            Pasenger_info.objects.create(
                contact_email=contact_email,
                contact_phone=contact_phone,
                source=source,
                destination=destination,
                cab_type=cab_type,
                first_name=first_name,
                last_name=last_name,
                gender=gender,
                age=age,
                seat=seat,
                amount=amount,
                price=price,
                gst_number=gst_number,
                gst_state=gst_state,
                gst_company=gst_company,
                total_price=total_price
            )

        # Redirect after saving
        return redirect('customer_info_final')

    # GET request: show form
    cab_id = request.GET.get('cab_id')
    seat_names = request.GET.get('seats', '')
    seat_prices = request.GET.get('prices', '')
    seat_gsts = request.GET.get('gsts', '')
    seat_amounts = request.GET.get('amounts', '')

    cab = CAB.objects.filter(id=cab_id).first() if cab_id else None

    seat_list = seat_names.split(',') if seat_names else []
    price_list = seat_prices.split(',') if seat_prices else []
    gst_list = seat_gsts.split(',') if seat_gsts else []
    amount_list = seat_amounts.split(',') if seat_amounts else []

    seat_details = []
    for i, s in enumerate(seat_list):
        seat_details.append({
            'seat': s,
            'price': price_list[i] if i < len(price_list) else '0',
            'gst': gst_list[i] if i < len(gst_list) else '0',
            'amount': amount_list[i] if i < len(amount_list) else '0',
            'index': i + 1
        })

    total_price = sum([float(seat['price']) for seat in seat_details if seat['price']])

    context = {
        "cab": cab,
        "seat_details": seat_details,
        "total_price": total_price,
    }
    return render(request, "passenger_info.html", context)


from django.shortcuts import render
from .models import Pasenger_info

def customer_info_final(request):
    phone = request.GET.get('phone')
    passenger = None
    if phone:
        passenger = Pasenger_info.objects.filter(contact_phone=phone).first()
    if not passenger:
        passenger = Pasenger_info.objects.last()
    return render(request, "customer_info_final.html", {'passenger': passenger})



def payment_page(request):
    return render(request, "payment_page.html")



# views.py
import random
import string
from io import BytesIO
from django.http import HttpResponse
from django.shortcuts import render, redirect
from PIL import Image, ImageDraw, ImageFont

def generate_captcha_text(length=5):
    characters = string.ascii_letters + string.digits  # a-z, A-Z, 0-9
    return ''.join(random.choices(characters, k=length))
def captcha_image(request):
    import random
    from PIL import Image, ImageDraw, ImageFont
    import io

    # Generate random captcha code
    captcha_text = ''.join(random.choices('ABCDEFGHJKLMNPQRSTUVWXYZ23456789', k=5))

    # Save in session
    request.session['captcha_code'] = captcha_text

    # Create image
    img = Image.new('RGB', (120, 40), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    draw.text((10, 10), captcha_text, fill=(0, 0, 0), font=font)

    # Send image as HTTP response
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)

    return HttpResponse(buffer, content_type='image/png')


def captcha_form(request):
    return render(request, 'captcha_form.html')

from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import CaptchaAttempt

import random
from django.core.mail import send_mail
from django.http import HttpResponse
from django.shortcuts import redirect

import random
from django.http import JsonResponse
from django.core.mail import send_mail

def validate_captcha(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        entered_captcha = request.POST.get("captcha", "").strip()
        session_captcha = request.session.get("captcha_code", "")

        is_valid = (
            entered_captcha.lower() == session_captcha.lower()
            if entered_captcha and session_captcha
            else False
        )

        if is_valid:
            # Generate 4-digit OTP
            otp = str(random.randint(1000, 9999))
            request.session["otp_code"] = otp
            request.session["otp_email"] = email

            send_mail(
                subject="Door Step Drop Cab Services OTP Code",
                message=f"Hello, your OTP is: {otp}. It will expire in 5 minutes.",
                from_email="mahindrag154@gmail.com",
                recipient_list=[email],
                fail_silently=False,
            )

            return JsonResponse({"status": "success", "message": f"CAPTCHA passed. OTP sent to {email}"})
        else:
            return JsonResponse({"status": "error", "message": "Invalid CAPTCHA. Please try again."})

    return JsonResponse({"status": "error", "message": "Invalid request."})


def resend_otp(request):
    if request.method == "POST":
        email = request.session.get("otp_email")

        if not email:
            return JsonResponse({"status": "error", "message": "No email found. Please try again."})

        # Generate new 4-digit OTP
        otp = str(random.randint(1000, 9999))
        request.session["otp_code"] = otp

        send_mail(
            subject="Your New OTP Code",
            message=f"Hello, your new OTP is: {otp}. It will expire in 5 minutes.",
            from_email="mahindrag154@gmail.com",
            recipient_list=[email],
            fail_silently=False,
        )

        return JsonResponse({"status": "success", "message": f"New OTP sent to {email}"})

    return JsonResponse({"status": "error", "message": "Invalid request."})
from django.http import JsonResponse, HttpResponseRedirect

def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp", "").strip()
        session_otp = request.session.get("otp_code", "")
        session_email = request.session.get("otp_email", "")

        if entered_otp and session_otp and entered_otp == session_otp:
            # OTP matched
            return JsonResponse({
                "status": "success",
                "message": f"OTP verified successfully for {session_email}"
            })
        else:
            # OTP mismatch
            return JsonResponse({
                "status": "error",
                "message": "Invalid OTP. Please try again."
            })

    return JsonResponse({"status": "error", "message": "Invalid request."})


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

from django.http import JsonResponse
from .models import UserDetail
from django.urls import reverse

def save_user_details(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        gender = request.POST.get("gender")
        dob = request.POST.get("dob")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        # Save data into DB
        UserDetail.objects.create(
            first_name=first_name,
            last_name=last_name,
            gender=gender,
            dob=dob,
            email=email,
            phone=phone,
        )

        # Send redirect URL in response
        return JsonResponse({
            "status": "success",
            "message": "Details saved successfully!",
            "redirect_url": reverse("main_index")   # ✅ will resolve to /main/
        })

    return JsonResponse({"status": "error", "message": "Invalid request"})

def main_index(request):
    source = request.GET.get('source', '')
    destination = request.GET.get('destination', '')
    journey_date = request.GET.get('date', '')

    sources = CAB.objects.values_list('source', flat=True).distinct()
    destinations = CAB.objects.values_list('destination', flat=True).distinct()

    buses = []
    if source and destination and journey_date:
        buses = CAB.objects.filter(
            source=source,
            destination=destination,
            date=journey_date
        )

    return render(request, "main_index.html", {
        "buses": buses,
        "source": source,
        "destination": destination,
        "date": journey_date,
        "sources": sources,
        "destinations": destinations,
    })

from django.http import JsonResponse
from django.urls import reverse
from .models import CabDriver
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.urls import reverse
from .models import CabDriver

def save_driver_details(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        gender = request.POST.get("gender")
        dob = request.POST.get("dob")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        aadhar_number = request.POST.get("aadhar_number")
        license_number = request.POST.get("license_number")
        cab_number = request.POST.get("cab_number")
        address = request.POST.get("address")

        # Handle files
        photo = request.FILES.get("photo")
        license_document = request.FILES.get("license_document")

        # Save data
        CabDriver.objects.create(
            first_name=first_name,
            last_name=last_name,
            gender=gender,
            dob=dob,
            email=email,
            phone=phone,
            aadhar_number=aadhar_number,
            license_number=license_number,
            cab_number=cab_number,
            address=address,
            photo=photo,
            license_document=license_document,
        )

        # Redirect back to add_driver page after saving
        return redirect("add_driver")

    return render(request, "add_driver.html")


def add_driver(request):
    return render(request, "add_driver.html")


def driver_list(request):
    drivers = CabDriver.objects.all().order_by("first_name")  # fetch all drivers
    return render(request, "driver_list.html", {"drivers": drivers})