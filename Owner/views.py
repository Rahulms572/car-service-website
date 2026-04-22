from urllib import request

from django.contrib import messages

from django.shortcuts import render
from django.shortcuts import redirect, get_object_or_404
from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import render,redirect
from Spareparts.models import *
from Guest.models import *
from Owner.models import *
from Admin.models import *
from Workshop.models import *
from Complaint.models import *
from django.utils import timezone

from django.db.models import Avg





from django.db.models import Avg, Count, Q

def HomePage(request):
    owner = request.session.get("oid")

    if not owner:
        return redirect("Guest:Login")
    
    posters = (
        tbl_workshop_poster.objects
        .filter(is_active=True)
        .select_related('workshop')
        .annotate(
            avg_rating=Avg('workshop__tbl_workshop_rating__rating')
        )
        .order_by('-avg_rating', '-created_at')[:5]
    )

    # Get count of pending spare part requests for this owner
    pending_spare_requests = tbl_sparepart_request.objects.filter(
        owner_id=owner,
        status=tbl_sparepart_request.STATUS_PENDING
    ).count()

    return render(request, 'Owner/HomePage.html', {
        'posters': posters,
        'pending_spare_requests': pending_spare_requests,
    })
   
def MyProfile(request):
    OwnerData = tbl_owner.objects.get(id=request.session['oid'])
    
    # Get vehicle count
    vehicle_count = tbl_ownervehicle.objects.filter(owner=OwnerData).count()
    
    # Get active bookings count (bookings that are not completed)
    # Status: 0=Booked, 1=Accepted, 3=Bill Generated, 4=Paid (these are active)
    # Status: 5=Completed (these are NOT active)
    from Workshop.models import tbl_servicebooking
    
    # Count active bookings (excluding completed/rejected)
    active_bookings = tbl_servicebooking.objects.filter(
        owner=OwnerData,
        booking_status__in=[
            tbl_servicebooking.STATUS_BOOKED,          # 0
            tbl_servicebooking.STATUS_ACCEPTED,        # 1
            tbl_servicebooking.STATUS_BILL_GENERATED,  # 3
            tbl_servicebooking.STATUS_PAID,            # 4
        ]
    ).count()
    
    # Get total services count (all bookings except rejected)
    total_services = tbl_servicebooking.objects.filter(
        owner=OwnerData
    ).exclude(
        booking_status=tbl_servicebooking.STATUS_REJECTED  # Exclude rejected
    ).count()
    
    # Get completed services count
    completed_services = tbl_servicebooking.objects.filter(
        owner=OwnerData,
        booking_status=tbl_servicebooking.STATUS_COMPLETED
    ).count()
    
    # Get today's bookings
    from django.utils import timezone
    from datetime import datetime
    today = timezone.now().date()
    today_bookings = tbl_servicebooking.objects.filter(
        owner=OwnerData,
        booking_date__date=today
    ).exclude(
        booking_status=tbl_servicebooking.STATUS_REJECTED
    ).count()
    
    # Get pending payments (bookings with bill generated but not paid)
    pending_payments = tbl_servicebooking.objects.filter(
        owner=OwnerData,
        booking_status=tbl_servicebooking.STATUS_BILL_GENERATED
    ).count()
    
    return render(request, 'Owner/MyProfile.html', {
        'OwnerData': OwnerData,
        'vehicle_count': vehicle_count,
        'active_bookings': active_bookings,
        'total_services': total_services,
        'completed_services': completed_services,
        'today_bookings': today_bookings,
        'pending_payments': pending_payments,
    })

def EditProfile(request):
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()
    OwnerData = tbl_owner.objects.get(id=request.session['oid'])

    if request.method == 'POST':
        OwnerData.owner_name = request.POST.get('txt_name')
        OwnerData.owner_email = request.POST.get('txt_email')
        OwnerData.owner_contact = request.POST.get('txt_contact')
        OwnerData.owner_address = request.POST.get('txt_address')
        OwnerData.place = tbl_place.objects.get(id=request.POST.get('sel_place'))

        # ✅ HANDLE PHOTO UPDATE
        if 'owner_photo' in request.FILES:
            OwnerData.owner_photo = request.FILES['owner_photo']

        OwnerData.save()

        return render(
            request,
            'Owner/MyProfile.html',
            {
                'OwnerData': OwnerData,
                'msg': "Data Updated"
            }
        )

    return render(request, 'Owner/EditProfile.html', {'OwnerData': OwnerData,'dist':dist,'pla':pla})


def ChangePassword(request):
    OwnerData = tbl_owner.objects.get(id=request.session['oid'])
    Ownerpassword = OwnerData.owner_password

    if request.method == 'POST':
        oldpassword = request.POST.get('txt_oldpassword')
        newpassword = request.POST.get('txt_newpassword')
        retypepassword = request.POST.get('txt_retypepassword')

        if oldpassword == Ownerpassword:

            if oldpassword == newpassword:
                return render(
                    request,
                    'Owner/ChangePassword.html',
                    {'msg': "You cannot use previous password"}
                )

            if newpassword == retypepassword:
                OwnerData.owner_password = newpassword
                OwnerData.save()
                return render(
                    request,
                    'Owner/MyProfile.html',
                    {'msg': "Password Updated Successfully"}
                )
            else:
                return render(
                    request,
                    'Owner/ChangePassword.html',
                    {'msg': "New password and Retype password do not match"}
                )
        else:
            return render(
                request,
                'Owner/ChangePassword.html',
                {'msg': "Old password incorrect"}
            )

    return render(request, 'Owner/ChangePassword.html')



def Addvehicle(request):
    owner_id = request.session.get("oid")
    
    if not owner_id:
        return redirect("Guest:Login")

    brand = tbl_vehiclebrand.objects.all()
    typedata = tbl_vehicletype.objects.all()
    model = tbl_vehiclemodel.objects.all()
    vehicledata = tbl_ownervehicle.objects.filter(owner_id=owner_id)

    # Get count of pending spare part requests for this owner
    pending_spare_requests = tbl_sparepart_request.objects.filter(
        owner_id=owner_id,
        status=tbl_sparepart_request.STATUS_PENDING
    ).count()

    if request.method == "POST":
        # Create new vehicle
        tbl_ownervehicle.objects.create(
            owner_id=owner_id,
            vehiclemodel_id=request.POST.get('sel_model'),
            engine_no=request.POST.get('txt_engineno'),
            chassis_no=request.POST.get('txt_chassisno'),
            registration_no=request.POST.get('txt_regno'),
        )
        
        # Redirect to the same page to show the updated vehicle list
        return redirect('Owner:Addvehicle')

    # For GET request, render the page with all data
    return render(request, "Owner/Addvehicle.html", {
        "pending_spare_requests": pending_spare_requests,
        "brand": brand,
        "typedata": typedata,
        "model": model,
        "vehicledata": vehicledata,
    })

def get_types(request):
    brand_id = request.GET.get('brand_id')
    types = tbl_vehicletype.objects.filter(vehiclebrand_id=brand_id).values('id', 'vehicletype_name')
    return JsonResponse(list(types), safe=False)


def get_models(request):
    type_id = request.GET.get('type_id')
    models = tbl_vehiclemodel.objects.filter(vehicletype_id=type_id).values('id', 'vehiclemodel_name')
    return JsonResponse(list(models), safe=False)

def editvehicle(request, vid):
    owner_id = request.session.get("oid")

    ov = tbl_ownervehicle.objects.get(id=vid, owner_id=owner_id)

    brand = tbl_vehiclebrand.objects.all()
    typedata = tbl_vehicletype.objects.all()
    model = tbl_vehiclemodel.objects.all()
    vehicledata = tbl_ownervehicle.objects.filter(owner_id=owner_id)

    if request.method == "POST":
        ov.vehiclemodel_id = request.POST.get('sel_model')
        ov.engine_no = request.POST.get('txt_engineno')
        ov.chassis_no = request.POST.get('txt_chassisno')
        ov.registration_no = request.POST.get('txt_regno')
        ov.save()
        return redirect('Owner:Addvehicle')

    return render(request, "Owner/Addvehicle.html", {
        "editvehicle": ov,
        "brand": brand,
        "typedata": typedata,
        "model": model,
        "vehicledata": vehicledata,
    })


def deletevehicle(request, vid):
    owner_id = request.session.get("oid")
    vehicle = get_object_or_404(tbl_ownervehicle, id=vid, owner_id=owner_id)
    vehicle.delete()
    return redirect("Owner:Addvehicle")



def ajaxtype(request):
    bid = request.GET.get('bid')
    data = tbl_vehicletype.objects.filter(vehiclebrand_id=bid)
    return render(request, 'Owner/AjaxVehicletype.html', {'plc': data})


def ajaxvehiclemodel(request):
    tid = request.GET.get('tid')
    data = tbl_vehiclemodel.objects.filter(vehicletype_id=tid)
    return render(request, 'Owner/AjaxVehiclemodel.html', {'model': data})





from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

def ServiceBooking(request):
    owner_id = request.session.get("oid")
    
    if not owner_id:
        return redirect("Guest:Login")

    # Get data for dropdowns and display
    stype = tbl_servicetype.objects.all()
    OVdata = tbl_ownervehicle.objects.filter(owner_id=owner_id)
    BookingData = tbl_servicebooking.objects.filter(owner_id=owner_id).order_by('-booking_date')
    
    # Get count of pending spare part requests for this owner
    pending_spare_requests = tbl_sparepart_request.objects.filter(
        owner_id=owner_id,
        status=tbl_sparepart_request.STATUS_PENDING
    ).count()

    if request.method == "POST":
        # Get form data
        vehicle_id = request.POST.get('sel_ownervehicle')
        workshop_id = request.POST.get('sel_workshop')
        subcategory_id = request.POST.get('sel_servicecategory')

        # Validate that all required fields are present
        if not all([vehicle_id, workshop_id, subcategory_id]):
            
            return render(request, 'Owner/ServiceBooking.html', {
                "OVdata": OVdata,
                "stype": stype,
                "BookingData": BookingData,
                "pending_spare_requests": pending_spare_requests,
                "error": "Please fill in all required fields","msg":"Please fill in all required fields"
            })

        # Get the vehicle and verify it belongs to the owner
        try:
            vehicle = tbl_ownervehicle.objects.get(
                id=vehicle_id,
                owner_id=owner_id
            )
        except tbl_ownervehicle.DoesNotExist:
            messages.error(request, "Invalid vehicle selected")
            return render(request, 'Owner/ServiceBooking.html', {
                "OVdata": OVdata,
                "stype": stype,
                "BookingData": BookingData,
                "pending_spare_requests": pending_spare_requests,
                "error": "Invalid vehicle selected","msg":"Invalid vehicle selected"
            })

        # Check for active bookings
        active_booking_exists = tbl_servicebooking.objects.filter(
            owner_id=owner_id,
            vehicle=vehicle,
            booking_status__in=[
                tbl_servicebooking.STATUS_BOOKED,        # 0
                tbl_servicebooking.STATUS_ACCEPTED,      # 1
                tbl_servicebooking.STATUS_BILL_GENERATED,# 3
                tbl_servicebooking.STATUS_PAID,          # 4
            ]
        ).exists()

        if active_booking_exists:
            
            return render(request, 'Owner/ServiceBooking.html', {
                "OVdata": OVdata,
                "stype": stype,
                "BookingData": BookingData,
                "pending_spare_requests": pending_spare_requests,
                "error": "This vehicle already has an active service booking","msg":"This vehicle already has an active service booking ⚠️"    
            })

        # Check if workshop provides this service
        service = tbl_myservices.objects.filter(
            workshop_id=workshop_id,
            servicecategory_id=subcategory_id,
            vehiclemodel_id=vehicle.vehiclemodel_id
        ).first()

        if not service:
            messages.error(request, "Selected workshop does not provide this service ❌")
            return render(request, 'Owner/ServiceBooking.html', {
                "OVdata": OVdata,
                "stype": stype,
                "BookingData": BookingData,
                "pending_spare_requests": pending_spare_requests,
                "error": "Selected workshop does not provide this service"
            })

        # Create the booking
        try:
            tbl_servicebooking.objects.create(
                owner_id=owner_id,
                vehicle=vehicle,
                workshop_id=workshop_id,
                subcategory_id=subcategory_id,
                servicebooking_amount=service.service_price
            )
            messages.success(request, "Service booked successfully ✅")
        except Exception as e:
            messages.error(request, f"Error creating booking: {str(e)}")
            return render(request, 'Owner/ServiceBooking.html', {
                "OVdata": OVdata,
                "stype": stype,
                "BookingData": BookingData,
                "pending_spare_requests": pending_spare_requests,
                "error": "Failed to create booking"
            })

        return redirect('Owner:ServiceBooking')

    # For GET request, render the page with all data
    return render(request, "Owner/ServiceBooking.html", {
        "OVdata": OVdata,
        "stype": stype,
        "BookingData": BookingData,
        "pending_spare_requests": pending_spare_requests,
    })






def AjaxBooking(request):
    servicetypeId = request.GET.get('St')
    servicecategoryData = tbl_servicecategory.objects.filter(
        servicetype_id=servicetypeId
    )
    return render(request, 'Owner/AjaxBooking.html', {
        'servicecat': servicecategoryData
    })

def AjaxWorkshop(request):

    cat_id = request.GET.get('cat_id')
    vehicle_id = request.GET.get('vehicle_id')

    vehicle = get_object_or_404(tbl_ownervehicle, id=vehicle_id)

    services = tbl_myservices.objects.filter(
    servicecategory_id=cat_id,
    vehiclemodel_id=vehicle.vehiclemodel_id,
    workshop__workshop_status=1   # ✅ ONLY APPROVED WORKSHOPS
    ).select_related('workshop')

    return render(request, "Owner/AjaxWorkshop.html", {
        "services": services
    })


from django.http import JsonResponse

def AjaxWorkshopDetails(request):

    workshop_id = request.GET.get('workshop_id')
    category_id = request.GET.get('category_id')
    vehicle_id = request.GET.get('vehicle_id')

    vehicle = get_object_or_404(tbl_ownervehicle, id=vehicle_id)

    service = tbl_myservices.objects.filter(
    workshop_id=workshop_id,
    workshop__workshop_status=1,   # 🔒 SECURITY CHECK
    servicecategory_id=category_id,
    vehiclemodel_id=vehicle.vehiclemodel_id
    ).first()

    if not service:
        return JsonResponse({"error": "Service not available"}, status=404)

    return JsonResponse({
        "workshop_name": service.workshop.workshop_name,
        "location": service.workshop.workshop_address,
        "description": service.servicecategory.servicecategory_dis,
        "price": str(service.service_price)
    })



def CancelBooking(request,cid):
    booking = get_object_or_404(tbl_servicebooking, id=cid, owner=request.session["oid"])

    # ❌ Block cancellation if workshop already accepted
    if booking.booking_status != tbl_servicebooking.STATUS_BOOKED:
        return redirect("Owner:ServiceBooking")

    booking.delete()
    return redirect("Owner:ServiceBooking")



def SpareRequests(request):
    owner = request.session.get("oid")

    if not owner:
        return redirect("Guest:Login")

    requests = tbl_sparepart_request.objects.filter(
        owner_id=owner
    ).select_related("sparepart", "workshop", "vehicle")

    # Calculate counts for summary cards
    pending_count = requests.filter(status=tbl_sparepart_request.STATUS_PENDING).count()
    approved_count = requests.filter(status=tbl_sparepart_request.STATUS_APPROVED).count()
    rejected_count = requests.filter(status=tbl_sparepart_request.STATUS_REJECTED).count()
    
    # You can also add counts for other statuses if needed
    ordered_count = requests.filter(status=tbl_sparepart_request.STATUS_ORDERED).count()
    shipped_count = requests.filter(status=tbl_sparepart_request.STATUS_SHIPED).count()
    delivered_count = requests.filter(status=tbl_sparepart_request.STATUS_ORDERDELIVERED).count()
    installed_count = requests.filter(status=tbl_sparepart_request.STATUS_INSTALLED).count()
    total_requests = requests.count()

    return render(
        request,
        "Owner/SpareRequests.html",
        {
            "requests": requests,
            "pending_count": pending_count,
            "approved_count": approved_count,
            "rejected_count": rejected_count,
            "ordered_count": ordered_count,
            "shipped_count": shipped_count,
            "delivered_count": delivered_count,
            "installed_count": installed_count,
            "total_requests": total_requests,
        }
    )


def AcceptRequest(request, rid):
    req = get_object_or_404(tbl_sparepart_request, id=rid)
    req.status = tbl_sparepart_request.STATUS_APPROVED
    req.save()
    return redirect("Owner:SpareRequests")



def RejectRequest(request, rid):
    req = get_object_or_404(tbl_sparepart_request, id=rid)

    req.status = tbl_sparepart_request.STATUS_REJECTED
    req.save()

    return redirect("Owner:SpareRequests")


from django.shortcuts import render, get_object_or_404, redirect
from Workshop.models import tbl_servicebooking
from django.contrib import messages

def PayBill(request, bid):
    booking = get_object_or_404(tbl_servicebooking, id=bid)

    if booking.booking_status != tbl_servicebooking.STATUS_BILL_GENERATED:
        return redirect('Owner:ServiceBooking')

    if request.method == "POST":
        booking.payment_mode = request.POST.get("payment_mode")
        booking.booking_status = tbl_servicebooking.STATUS_PAID
        booking.save()

      
        return render(request,'Owner/ServiceBooking.html',{'msg':"Payment successful"})

    return render(request, 'Owner/PayBill.html', {
        'booking': booking
    })




def OwnerServiceCompleted(request):
    oid = request.session.get("oid")

    completed = tbl_servicebooking.objects.filter(
        owner_id=oid,
        booking_status=tbl_servicebooking.STATUS_COMPLETED
    ).order_by("-id")

    # ✅ rating check PER SERVICE BOOKING
    for b in completed:
        b.is_rated = tbl_workshop_rating.objects.filter(
            servicebooking=b
        ).exists()

    return render(request, "Owner/ServiceCompleted.html", {
        "completed": completed
    })


from django.shortcuts import get_object_or_404, redirect

def RateWorkshop(request, booking_id):
    oid = request.session.get("oid")
    if not oid:
        return redirect("Guest:Login")

    booking = get_object_or_404(
        tbl_servicebooking,
        id=booking_id,
        owner_id=oid
    )

    owner = booking.owner
    workshop = booking.workshop

    # 🔒 prevent duplicate rating FOR THIS BOOKING
    if tbl_workshop_rating.objects.filter(servicebooking=booking).exists():
        return redirect("Owner:OwnerServiceCompleted")

    if request.method == "POST":
        rating = request.POST.get("rating")
        review = request.POST.get("review")

        tbl_workshop_rating.objects.create(
            servicebooking=booking,
            workshop=workshop,
            owner=owner,
            rating=rating,
            review=review
        )

        return redirect(
            "Owner:OwnerServiceCompleted"
        )

    return render(request, "Owner/RateWorkshop.html", {
        "booking": booking,
        "workshop": workshop
    })





def WorkshopComplaint(request, booking_id):
    oid = request.session.get("oid")
    if not oid:
        return redirect("Guest:Login")

    booking = get_object_or_404(
        tbl_servicebooking,
        id=booking_id,
        owner_id=oid
    )

    complaint = tbl_workshop_complaint.objects.filter(
        booking=booking
    ).first()

    if request.method == "POST":
        complaint_text = request.POST.get("complaint")

        if not complaint:
            tbl_workshop_complaint.objects.create(
                booking=booking,
                workshop=booking.workshop,
                owner=booking.owner,
                complaint_text=complaint_text
            )

        return redirect("Owner:WorkshopComplaint", booking_id=booking.id)

    return render(request, "Owner/WorkshopComplaint.html", {
        "booking": booking,
        "complaint": complaint
    })



def owner_website_complaint(request):
    oid = request.session.get("oid")   # owner login session
    
    if not oid:
        return redirect("Guest:login")   # safety check

    owner = tbl_owner.objects.get(id=oid)

    # Submit complaint
    if request.method == "POST":
        complaint_text = request.POST.get("complaint_text")
        rating = request.POST.get("rating", 5)  # Default to 5 if not provided

        tbl_owner_website_complaint.objects.create(
            owner=owner,
            complaint_text=complaint_text,
            rating=rating
        )

        # Fetch complaints AFTER saving
        complaints = tbl_owner_website_complaint.objects.filter(owner=owner)

        return render(request, "Owner/OwnerWebsiteComplaint.html", {
            'msg': "Complaint submitted",
            "complaints": complaints
        })

    # For GET request
    complaints = tbl_owner_website_complaint.objects.filter(owner=owner)

    return render(request, "Owner/OwnerWebsiteComplaint.html", {
        "complaints": complaints
    })

def OwnerLogout(request):
    if 'oid' in request.session:
        del request.session['oid']
    return redirect('Guest:Login')

def About(request):

    # Top Admin (first one)
    admin = tbl_admin.objects.first()

    # Only accepted workshops
    workshops = tbl_workshop.objects.filter(workshop_status=1).order_by('-id')[:4]

    # Only accepted spare part stores
    sparestores = tbl_sparepartstore.objects.filter(sparepartstore_status=1).order_by('-id')[:4]

    return render(request, "Owner/About.html", {
        "admin": admin,
        "workshops": workshops,
        "sparestores": sparestores,
    })

def Service(request):
    # Fetch all website complaints (latest first)
    testimonials = tbl_owner_website_complaint.objects.select_related('owner').order_by('-created_at')

    # Your existing data (if already passing OVdata, stype etc.)
    OVdata = tbl_ownervehicle.objects.filter(owner=request.session.get("oid"))
    stype = tbl_servicetype.objects.all()

    return render(request, "Owner/Service.html", {
        "testimonials": testimonials,
        "OVdata": OVdata,
        "stype": stype,
    })

def OwnerDelete(request):
    if 'oid' not in request.session:
        return redirect('Guest:Login')

    owner = tbl_owner.objects.get(id=request.session['oid'])

    # 🔍 Check active bookings
    active_bookings = tbl_servicebooking.objects.filter(
        owner=owner,
        booking_status__in=[
            tbl_servicebooking.STATUS_BOOKED,
            tbl_servicebooking.STATUS_ACCEPTED,
            tbl_servicebooking.STATUS_BILL_GENERATED,
            tbl_servicebooking.STATUS_PAID,
        ]
    ).exists()

    # ❌ If active booking exists
    if active_bookings:
        return render(request, 'Owner/MyProfile.html', {
            'OwnerData': owner,
            'msg': "You cannot delete account. Active bookings exist!"
        })

    # ✅ Delete owner (CASCADE will auto delete related records)
    owner.delete()

    # ✅ Clear session safely
    request.session.flush()

    # ✅ Return Login page with alert
    return render(request, 'Guest/Login.html', {
        'msg': "Deleted Account Successfully"
    })



def owner_website_complaint(request):
    oid = request.session.get("oid")   # owner login session
    
    if not oid:
        return redirect("Guest:login")   # safety check

    owner = tbl_owner.objects.get(id=oid)

    # Submit complaint
    if request.method == "POST":
        complaint_text = request.POST.get("complaint_text")
        rating = request.POST.get("rating", 5)  # Default to 5 if not provided

        # Create new complaint with rating
        tbl_owner_website_complaint.objects.create(
            owner=owner,
            complaint_text=complaint_text,
            rating=rating
        )

        # Fetch complaints AFTER saving
        complaints = tbl_owner_website_complaint.objects.filter(owner=owner).order_by('-created_at')

        return render(request, "Owner/OwnerWebsiteComplaint.html", {
            'msg': "Feedback submitted successfully!",
            "complaints": complaints
        })

    # For GET request - fetch owner's complaints
    complaints = tbl_owner_website_complaint.objects.filter(owner=owner).order_by('-created_at')

    return render(request, "Owner/OwnerWebsiteComplaint.html", {
        "complaints": complaints
    })

