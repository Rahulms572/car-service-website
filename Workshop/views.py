from django.shortcuts import render
from Admin.models import *
from Guest.models import *
from Workshop.models import *
from Spareparts.models import *
from Complaint.models import *
from django.shortcuts import redirect
from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404, redirect
from django.http import JsonResponse
from django.db.models import Sum, F
from decimal import Decimal
from django.contrib import messages
from django.utils import timezone
from django.http import HttpResponse

# Helper function to get workshop data
def get_workshop_data(request):
    """Helper function to get workshop data from session"""
    return tbl_workshop.objects.get(id=request.session['wid'])

# Create your views here.
def Dashboard(request):
    workshop = get_workshop_data(request)
    
    # Check for new bookings (status = 0 means new booking)
    new_bookings_count = tbl_servicebooking.objects.filter(
        workshop=workshop,
        booking_status=0  # STATUS_BOOKED = 0
    ).count()
    
    # Get recent bookings (last 10)
    recent_bookings = tbl_servicebooking.objects.filter(
        workshop=workshop
    ).select_related('owner', 'vehicle').order_by('-booking_date')[:10]
    
    return render(request, 'Workshop/Dashboard.html', {
        'workshop': workshop,
        'new_bookings_count': new_bookings_count,
        'recent_bookings': recent_bookings
    })


def Myprofile(request):
    workshop = get_workshop_data(request)
    return render(request, 'Workshop/Myprofile.html', {'workshop': workshop})

def Editprofile(request):
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()
    workshop = get_workshop_data(request)

    if request.method == 'POST':
        workshop.workshop_name = request.POST.get('txt_name')
        workshop.workshop_email = request.POST.get('txt_email')
        workshop.workshop_contact = request.POST.get('txt_contact')
        workshop.workshop_address = request.POST.get('txt_address')
        workshop.place = tbl_place.objects.get(id=request.POST.get('sel_place'))

        # HANDLE FILE UPDATES
        if 'workshop_photo' in request.FILES:
            workshop.workshop_photo = request.FILES['workshop_photo']

        if 'workshop_logo' in request.FILES:
            workshop.workshop_logo = request.FILES['workshop_logo']

        if 'service_providedcars' in request.FILES:
            workshop.service_providedcars = request.FILES['service_providedcars']

        if 'workshop_proof' in request.FILES:
            workshop.workshop_proof = request.FILES['workshop_proof']

        workshop.save()

        return render(
            request,
            'Workshop/Myprofile.html',
            {
                'workshop': workshop,
                'msg': "Data Updated Successfully"
            }
        )

    return render(request, 'Workshop/Editprofile.html', {'workshop': workshop,'dist':dist,'pla':pla})

def Changepassword(request):
    workshop = get_workshop_data(request)
    Workshoppassword = workshop.workshop_password

    if request.method == 'POST':
        oldpassword = request.POST.get('txt_oldpassword')
        newpassword = request.POST.get('txt_newpassword')
        retypepassword = request.POST.get('txt_retypepassword')

        if oldpassword == Workshoppassword:

            if oldpassword == newpassword:
                return render(
                    request,
                    'Workshop/ChangePassword.html',
                    {'workshop': workshop, 'msg': "You cannot use previous password"}
                )

            if newpassword == retypepassword:
                workshop.workshop_password = newpassword
                workshop.save()
                return render(
                    request,
                    'Workshop/Myprofile.html',
                    {'workshop': workshop, 'msg': "Password Updated Successfully"}
                )
            else:
                return render(
                    request,
                    'Workshop/ChangePassword.html',
                    {'workshop': workshop, 'msg': "New password and Retype password do not match"}
                )
        else:
            return render(
                request,
                'Workshop/ChangePassword.html',
                {'workshop': workshop, 'msg': "Old password incorrect"}
            )

    return render(request, 'Workshop/ChangePassword.html', {'workshop': workshop})

def MyService(request):
    workshop = get_workshop_data(request)

    servicetype = tbl_servicetype.objects.all()
    vehiclemodels = tbl_vehiclemodel.objects.all()
    myservices = tbl_myservices.objects.filter(workshop=workshop)

    # 🚫 BLOCK IF NOT APPROVED
    if workshop.workshop_status != 1:
        return render(request, 'Workshop/MyService.html', {
            'workshop': workshop,
            'servicetype': servicetype,
            'vehiclemodels': vehiclemodels,
            'myservices': myservices,
            'not_approved': True
        })

    # ✅ ONLY APPROVED WORKSHOP CAN ADD SERVICE
    if request.method == "POST":
        servicecategory_id = request.POST.get('sel_servicecategory')
        vehiclemodel_id = request.POST.get('sel_vehiclemodel')
        service_price = request.POST.get('txt_serviceprice')

        tbl_myservices.objects.create(
            servicecategory=tbl_servicecategory.objects.get(id=servicecategory_id),
            vehiclemodel=tbl_vehiclemodel.objects.get(id=vehiclemodel_id),
            workshop=workshop,
            service_price=service_price
        )

        return render(request, 'Workshop/MyService.html', {
            'workshop': workshop,
            'servicetype': servicetype,
            'vehiclemodels': vehiclemodels,
            'myservices': myservices,
            'msg': "Service inserted successfully"
        })

    return render(request, 'Workshop/MyService.html', {
        'workshop': workshop,
        'servicetype': servicetype,
        'vehiclemodels': vehiclemodels,
        'myservices': myservices
    })

def Changemyservice(request, emy):
    workshop = get_workshop_data(request)

    servicetype = tbl_servicetype.objects.all()
    vehiclemodels = tbl_vehiclemodel.objects.all()

    editmy = tbl_myservices.objects.get(id=emy)

    if request.method == "POST":
        editmy.servicecategory = tbl_servicecategory.objects.get(
            id=request.POST.get('sel_servicecategory')
        )
        editmy.vehiclemodel = tbl_vehiclemodel.objects.get(
            id=request.POST.get('sel_vehiclemodel')
        )
        editmy.service_price = request.POST.get('txt_serviceprice')
        editmy.save()

        myservices = tbl_myservices.objects.filter(workshop=workshop)

        return render(request, 'Workshop/MyService.html', {
            'workshop': workshop,
            'msg': "Service updated successfully",
            'servicetype': servicetype,
            'vehiclemodels': vehiclemodels,
            'myservices': myservices
        })

    myservices = tbl_myservices.objects.filter(workshop=workshop)

    return render(request, 'Workshop/MyService.html', {
        'workshop': workshop,
        'editmy': editmy,
        'servicetype': servicetype,
        'vehiclemodels': vehiclemodels,
        'myservices': myservices
    })

def deletemyservice(request, dmy):
    workshop = get_workshop_data(request)

    tbl_myservices.objects.get(id=dmy).delete()

    servicetype = tbl_servicetype.objects.all()
    vehiclemodels = tbl_vehiclemodel.objects.all()
    myservices = tbl_myservices.objects.filter(workshop=workshop)

    return render(request, 'Workshop/MyService.html', {
        'workshop': workshop,
        'msg': "Service deleted successfully",
        'servicetype': servicetype,
        'vehiclemodels': vehiclemodels,
        'myservices': myservices
    })

def AjaxMyService(request):
    servicetypeId = request.GET.get('St')
    servicecategoryData = tbl_servicecategory.objects.filter(
        servicetype_id=servicetypeId
    )
    return render(request, 'Workshop/AjaxMyService.html', {
        'servicecat': servicecategoryData
    })

def BookingAlert(request):
    workshop = get_workshop_data(request)

    # All bookings
    BooKed = tbl_servicebooking.objects.filter(workshop=workshop)

    # ✅ Status based counts
    pending_count = BooKed.filter(
        booking_status=tbl_servicebooking.STATUS_BOOKED
    ).count()

    accepted_count = BooKed.filter(
        booking_status=tbl_servicebooking.STATUS_ACCEPTED
    ).count()

    rejected_count = BooKed.filter(
        booking_status=tbl_servicebooking.STATUS_REJECTED
    ).count()

    not_approved = workshop.workshop_status != 1

    return render(request, 'Workshop/BookingAlert.html', {
        'workshop': workshop,
        'BooKed': BooKed,
        'pending_count': pending_count,
        'accepted_count': accepted_count,
        'rejected_count': rejected_count,
        'not_approved': not_approved
    })

def get_new_bookings_count(request):
    """AJAX endpoint to get new bookings count"""
    if 'wid' not in request.session:
        return JsonResponse({'count': 0})
    
    workshop = get_workshop_data(request)
    
    # Count bookings with status 0 (new bookings)
    new_count = tbl_servicebooking.objects.filter(
        workshop=workshop,
        booking_status=0  # STATUS_BOOKED
    ).count()
    
    return JsonResponse({'count': new_count})
def AcceptBooking(request, bid):
    workshop = get_workshop_data(request)

    # 🚫 BLOCK IF WORKSHOP NOT APPROVED
    if workshop.workshop_status != 1:
        return redirect('Workshop:BookingAlert')

    booking = get_object_or_404(
        tbl_servicebooking,
        id=bid,
        workshop=workshop
    )

    booking.booking_status = 1  # accepted
    booking.save()

    return redirect('Workshop:BookingAlert')


def RejectBooking(request, bid):
    workshop = get_workshop_data(request)

    # 🚫 BLOCK IF WORKSHOP NOT APPROVED
    if workshop.workshop_status != 1:
        return redirect('Workshop:BookingAlert')

    booking = get_object_or_404(
        tbl_servicebooking,
        id=bid,
        workshop=workshop
    )

    booking.booking_status = 2  # rejected
    booking.save()

    return redirect('Workshop:BookingAlert')

def GarageHome(request):
    workshop = get_workshop_data(request)
    
    # Get all garage vehicles (status 1,2,3,4)
    Gcars = tbl_servicebooking.objects.filter(
        booking_status__in=[1,2,3,4],
        workshop=workshop
    ).order_by('-booking_date')  # Latest first
    
    # Calculate counts for status cards
    all_workshop_bookings = tbl_servicebooking.objects.filter(workshop=workshop)
    
    in_progress_count = all_workshop_bookings.filter(booking_status=1).count()  # STATUS_ACCEPTED
    waiting_payment_count = all_workshop_bookings.filter(booking_status=3).count()  # STATUS_BILL_GENERATED
    delivered_count = all_workshop_bookings.filter(booking_status=5).count()  # STATUS_COMPLETED
    
    # Get bill message from session if exists
    bill = None
    if 'bill_msg' in request.session:
        bill = request.session.pop('bill_msg')

    return render(request, 'Workshop/Garage.html', {
        'workshop': workshop,
        'Gcars': Gcars,
        'in_progress_count': in_progress_count,
        'waiting_payment_count': waiting_payment_count,
        'delivered_count': delivered_count,
        'bill': bill
    })


def UpdateWork(request, id):
    workshop = get_workshop_data(request)
    booking = get_object_or_404(tbl_servicebooking, id=id)

    models = tbl_vehiclemodel.objects.all()

    # Default empty querysets
    categories = tbl_spcategory.objects.none()
    subcategories = tbl_spsubcategory.objects.none()
    parts = tbl_sparepart.objects.none()

    brands = tbl_spbrand.objects.all()
    sparepartstores = tbl_sparepartstore.objects.all()

    requests = tbl_sparepart_request.objects.filter(servicebooking=booking)

    # Get selected values (works for both GET and POST)
    sel_model = request.POST.get("sel_model") or request.GET.get("sel_model")
    sel_category = request.POST.get("sel_category") or request.GET.get("sel_category")
    sel_subcategory = request.POST.get("sel_subcategory") or request.GET.get("sel_subcategory")
    sel_brand = request.POST.get("sel_brand") or request.GET.get("sel_brand")
    sel_sparepartstore = request.POST.get("sel_sparepartstore") or request.GET.get("sel_sparepartstore")

    # STEP 1: If model selected → load categories
    if sel_model:
        categories = tbl_spcategory.objects.filter(vehiclemodel_id=sel_model)

    # STEP 2: If category selected → load subcategories
    if sel_category:
        subcategories = tbl_spsubcategory.objects.filter(spcategory_id=sel_category)

    # STEP 3: Only show parts AFTER model is selected
    if sel_model:
        parts = tbl_sparepart.objects.filter(vehiclemodel_id=sel_model)

        if sel_category:
            parts = parts.filter(spcategory_id=sel_category)

        if sel_subcategory:
            parts = parts.filter(spsubcategory_id=sel_subcategory)

        if sel_brand:
            parts = parts.filter(brand_id=sel_brand)

        if sel_sparepartstore:
            parts = parts.filter(sparepartstore_id=sel_sparepartstore)

    context = {
        "workshop": workshop,
        "booking": booking,
        "models": models,
        "categories": categories,
        "subcategories": subcategories,
        "brands": brands,
        "sparepartstores": sparepartstores,
        "parts": parts,
        "requests": requests,
        "sel_model": sel_model,
        "sel_category": sel_category,
        "sel_subcategory": sel_subcategory,
        "sel_brand": sel_brand,
        "sel_sparepartstore": sel_sparepartstore,
    }

    return render(request, "Workshop/UpdateWork.html", context)

def get_spareparts(request):
    model = request.GET.get('model')
    category = request.GET.get('category')
    subcategory = request.GET.get('subcategory')
    brand = request.GET.get('brand')
    sparepartstore = request.GET.get('sparepartstore')

    parts = tbl_sparepart.objects.all()

    if model:
        parts = parts.filter(vehiclemodel_id=model)
    if category:
        parts = parts.filter(spcategory_id=category)
    if subcategory:
        parts = parts.filter(spsubcategory_id=subcategory)
    if brand:
        parts = parts.filter(brand_id=brand)
    if sparepartstore:
        parts = parts.filter(sparepartstore_id=sparepartstore)


    data = []
    for p in parts:
        data.append({
            'id': p.id,
            'name': p.part_name,
            'price': float(p.price)
        })

    return JsonResponse({'parts': data})

def SparePartDetail(request, part_id, booking_id):
    workshop = get_workshop_data(request)
    part = get_object_or_404(tbl_sparepart, id=part_id)
    booking = get_object_or_404(tbl_servicebooking, id=booking_id)

    if request.method == "POST":
        quantity = int(request.POST.get("quantity", 1))

        already_requested = tbl_sparepart_request.objects.filter(
            servicebooking=booking,
            sparepart=part
        ).exists()

        if not already_requested:
            tbl_sparepart_request.objects.create(
                servicebooking=booking,
                sparepart=part,
                 
                owner=booking.owner,
                workshop=booking.workshop,
                vehicle=booking.vehicle,
                quantity=quantity,
                status=tbl_sparepart_request.STATUS_PENDING
            )

        return redirect("Workshop:UpdateWork", id=booking.id)

    context = {
        "workshop": workshop,
        "part": part,
        "booking_id": booking.id,
    }
    return render(request, "Workshop/SparePartDetail.html", context)

def SparePartAdd(request):
    workshop = get_workshop_data(request)
    models = tbl_vehiclemodel.objects.all()
    categories = tbl_spcategory.objects.all()
    subcategories = tbl_spsubcategory.objects.all()
    brands = tbl_spbrand.objects.all()
    parts = tbl_sparepart.objects.all()

    sel_model = request.POST.get('sel_model')
    sel_category = request.POST.get('sel_category')
    sel_subcategory = request.POST.get('sel_subcategory')
    sel_brand = request.POST.get('sel_brand')

    if sel_model:
        parts = parts.filter(vehiclemodel_id=sel_model)
    if sel_category:
        parts = parts.filter(category_id=sel_category)
    if sel_subcategory:
        parts = parts.filter(subcategory_id=sel_subcategory)
    if sel_brand:
        parts = parts.filter(brand_id=sel_brand)

    return render(request, 'Workshop/SparePartAdd.html', {
        'workshop': workshop,
        'models': models,
        'categories': categories,
        'subcategories': subcategories,
        'brands': brands,
        'parts': parts
    })

def SparePartFilter(request):
    parts = tbl_sparepart.objects.all()

    model = request.GET.get('model')
    category = request.GET.get('category')
    subcategory = request.GET.get('subcategory')
    brand = request.GET.get('brand')

    if model:
        parts = parts.filter(vehiclemodel_id=model)
    if category:
        parts = parts.filter(category_id=category)
    if subcategory:
        parts = parts.filter(subcategory_id=subcategory)
    if brand:
        parts = parts.filter(brand_id=brand)

    data = []
    for p in parts:
        data.append({
            'id': p.id,
            'part_name': p.part_name,
            'price': float(p.price),
            'image': p.image.url if p.image else '/static/Workshop/placeholder.png'
        })

    return JsonResponse(data, safe=False)

def DeleteSpareRequest(request, rid):
    workshop = get_workshop_data(request)
    req = get_object_or_404(tbl_sparepart_request, id=rid)

    if req.status in [
        tbl_sparepart_request.STATUS_PENDING,
        tbl_sparepart_request.STATUS_APPROVED,
        tbl_sparepart_request.STATUS_REJECTED
    ]:
        req.delete()
        messages.success(request, "Spare part request deleted successfully.")
    else:
        messages.error(request, "Cannot delete. Order already processed.")

    return redirect("Workshop:UpdateWork", id=req.servicebooking.id)

def SpareCheckout(request, rid):
    workshop = get_workshop_data(request)
    req = get_object_or_404(tbl_sparepart_request, id=rid)
    total = req.quantity * req.sparepart.price

    if request.method == "POST":
        return redirect("Workshop:SparePayment", rid=rid)

    return render(request, "Workshop/SpareCheckout.html", {
        "workshop": workshop,
        "req": req,
        "total": total
    })

def SparePayment(request, rid):
    workshop = get_workshop_data(request)
    req = get_object_or_404(tbl_sparepart_request, id=rid)
    total = req.quantity * req.sparepart.price

    if request.method == "POST":
        
        # ✅ IMPORTANT CHECK (only approved requests can be paid)
        if req.status != tbl_sparepart_request.STATUS_APPROVED:
            return HttpResponse("Not allowed", status=403)

        # ✅ Assign store NOW
        req.sparepartstore = req.sparepart.sparepartstore

        # ✅ Update status
        req.status = tbl_sparepart_request.STATUS_ORDERED
        req.remarks = "Payment completed"
        req.save()

        return redirect("Workshop:UpdateWork", req.servicebooking.id)

    return render(request, "Workshop/SparePayment.html", {
        "workshop": workshop,
        "req": req,
        "total": total
    })

def MarkSpareInstalled(request, rid):
    workshop = get_workshop_data(request)
    spare_request = get_object_or_404(tbl_sparepart_request, id=rid)

    if spare_request.status == spare_request.STATUS_ORDERDELIVERED:
        spare_request.status = spare_request.STATUS_INSTALLED
        spare_request.save()

    return redirect('Workshop:UpdateWork', spare_request.servicebooking.id)


def Workdone(request, bid):
    workshop = get_workshop_data(request)
    booking = get_object_or_404(tbl_servicebooking, id=bid)

    if not booking.can_work_done:
        messages.error(request, "Cannot mark as done. Some spare parts are still in progress.")
        return redirect('Workshop:GarageHome')

    spare_total = tbl_sparepart_request.objects.filter(
        servicebooking=booking,
        status=tbl_sparepart_request.STATUS_INSTALLED
    ).aggregate(
        total=Sum(F('quantity') * F('sparepart__price'))
    )['total'] or Decimal('0')

    if request.method == "POST" and request.POST.get("confirm") == "1":
        extra_amount = Decimal(request.POST.get('extra_amount', '0'))
        total_amount = booking.servicebooking_amount + spare_total + extra_amount

        booking.spareparts_amount = spare_total
        booking.extrawork_amount = extra_amount
        booking.total_amount = total_amount
        # Change to BILL_GENERATED (3) instead of COMPLETED (5)
        booking.booking_status = tbl_servicebooking.STATUS_BILL_GENERATED
        booking.save()

        messages.success(request, "Work completed. Bill generated successfully!")
        return redirect('Workshop:GarageHome')

    if request.method == "POST":
        extra_amount = Decimal(request.POST.get('extra_amount', '0'))
        total_amount = booking.servicebooking_amount + spare_total + extra_amount

        return render(request, 'Workshop/BillPreview.html', {
            'workshop': workshop,
            'booking': booking,
            'servicebooking_amount': booking.servicebooking_amount,
            'spare_total': spare_total,
            'extra_amount': extra_amount,
            'total_amount': total_amount
        })

    return render(request, 'Workshop/Billing.html', {
        'workshop': workshop,
        'booking': booking,
        'spare_total': spare_total
    })


def ConfirmBill(request, bid):
    workshop = get_workshop_data(request)
    booking = get_object_or_404(tbl_servicebooking, id=bid)

    spare_total = tbl_sparepart_request.objects.filter(
        servicebooking=booking,
        status=tbl_sparepart_request.STATUS_INSTALLED
    ).aggregate(total=Sum(F('quantity') * F('sparepart__price')))['total'] or Decimal('0')

    extra_amount = Decimal(request.POST.get('extra_amount', '0'))

    booking.extrawork_amount = extra_amount
    booking.spareparts_amount = spare_total
    booking.total_amount = booking.servicebooking_amount + spare_total + extra_amount
    booking.booking_status = tbl_servicebooking.STATUS_BILL_GENERATED
    booking.save()

    messages.success(request, "Bill generated successfully!")
    return redirect('Workshop:GarageHome')

def MarkDelivered(request, bid):
    workshop = get_workshop_data(request)
    booking = get_object_or_404(tbl_servicebooking, id=bid)

    if booking.booking_status != tbl_servicebooking.STATUS_PAID:
        messages.error(request, "Payment not completed yet")
        return redirect('Workshop:GarageHome')

    booking.booking_status = tbl_servicebooking.STATUS_COMPLETED 
    booking.save()

    messages.success(request, "Vehicle delivered successfully")
    return redirect('Workshop:GarageHome')

def ServiceHistory(request):
    workshop = get_workshop_data(request)
    reg_no = request.GET.get("registration_no")

    history = tbl_servicebooking.objects.filter(
        workshop=workshop,
        booking_status=tbl_servicebooking.STATUS_COMPLETED
    )

    if reg_no:
        history = history.filter(
            vehicle_id__registration_no__icontains=reg_no
        )

    history = history.order_by("-id")

    for b in history:
        b.replaced_parts = tbl_sparepart_request.objects.filter(
            servicebooking=b,
            status=tbl_sparepart_request.STATUS_INSTALLED
        )

    return render(request, "Workshop/ServiceHistory.html", {
        "workshop": workshop,
        "history": history,
        "reg_no": reg_no
    })

def WorkshopComplaintList(request):
    workshop = get_workshop_data(request)

    # Filter complaints that have a booking (exclude web complaints without booking)
    complaints = tbl_workshop_complaint.objects.filter(
        workshop=workshop,
        booking__isnull=False  # Only include complaints that have a booking
    ).select_related(
        'booking', 
        'booking__vehicle', 
        'booking__vehicle__vehiclemodel',
        'owner'
    ).order_by("-created_at")
    
    # Calculate counts for statistics
    pending_count = complaints.filter(status=0).count()
    resolved_count = complaints.filter(status=1).count()

    return render(request, "Workshop/WorkshopComplaintView.html", {
        "workshop": workshop,
        "complaints": complaints,
        "pending_count": pending_count,
        "resolved_count": resolved_count
    })


def WorkshopComplaintReply(request, wcid):
    workshop = get_workshop_data(request)

    complaint = get_object_or_404(
        tbl_workshop_complaint,
        id=wcid,
        workshop=workshop
    )

    if request.method == "POST":
        reply = request.POST.get("reply")
        complaint.reply_text = reply
        complaint.status = 1  # resolved
        complaint.save()

        return render(request, "Workshop/WorkshopComplaintReply.html", {
            "workshop": workshop,
            "complaint": complaint,
            'msg': "Replied"
        })
    
    return render(request, "Workshop/WorkshopComplaintReply.html", {
        "workshop": workshop,
        "complaint": complaint
    })

def MarkInstalled(request, rid):
    workshop = get_workshop_data(request)
    req = get_object_or_404(tbl_sparepart_request, id=rid)

    req.status = tbl_sparepart_request.STATUS_INSTALLED
    req.save()

    return redirect("Workshop:UpdateWork", req.servicebooking.id)

def MarkNotSuitable(request, id):
    workshop = get_workshop_data(request)
    spare_req = get_object_or_404(tbl_sparepart_request, id=id)

    if request.method == "POST":
        reason = request.POST.get("reason")

        spare_req.status = tbl_sparepart_request.STATUS_NOT_SUITABLE
        spare_req.remarks = reason
        spare_req.save()

        return redirect("Workshop:SparepartRequestList")

    return render(request, "Workshop/NotSuitable.html", {
        "workshop": workshop,
        "req": spare_req
    })

def RequestNewSparePart(request, old_req_id):
    workshop = get_workshop_data(request)
    old_req = get_object_or_404(tbl_sparepart_request, id=old_req_id)

    if old_req.status != tbl_sparepart_request.STATUS_RETURNED:
        messages.error(request, "You can only request a new part after the previous one is returned.")
        return redirect("Workshop:SparepartRequestList")

    if request.method == "POST":
        new_sparepart_id = request.POST.get("sparepart_id")
        quantity = int(request.POST.get("quantity", 1))
        new_sparepart = get_object_or_404(tbl_sparepart, id=new_sparepart_id)

        tbl_sparepart_request.objects.create(
            servicebooking=old_req.servicebooking,
            owner=old_req.owner,
            workshop=old_req.workshop,
            vehicle=old_req.vehicle,
            sparepart=new_sparepart,
            quantity=quantity
        )

        messages.success(request, "New spare part request submitted successfully!")
        return redirect("Workshop:SparepartRequestList")

    available_spares = tbl_sparepart.objects.filter(vehiclemodel=old_req.vehicle.vehiclemodel)
    return render(request, "Workshop/RequestNewSparePart.html", {
        "workshop": workshop,
        "old_req": old_req,
        "available_spares": available_spares
    })

def SparepartRequestList(request):
    workshop = get_workshop_data(request)
    requests = tbl_sparepart_request.objects.filter(
        workshop=workshop
    ).order_by("-request_date")

    for r in requests:
        r.product_rated = tbl_sparepart_rating.objects.filter(
            sparepart_request=r,
            workshop=workshop
        ).exists()

        r.store_rated = tbl_store_rating.objects.filter(
            sparepart_request=r,
            workshop=workshop
        ).exists()

    return render(request, "Workshop/SparepartRequestList.html", {
        "workshop": workshop,
        "requests": requests
    })

def RateSparePart(request, rid):
    workshop = get_workshop_data(request)
    req = get_object_or_404(tbl_sparepart_request, id=rid)

    if tbl_sparepart_rating.objects.filter(
        sparepart_request=req,
        workshop=workshop
    ).exists():
        return redirect("SparepartRequestList")

    if request.method == "POST":
        rating = request.POST.get("rating")
        review = request.POST.get("review", "")

        tbl_sparepart_rating.objects.create(
            sparepart_request=req,
            workshop=workshop,
            rating=rating,
            review=review
        )

        return render(request, "Workshop/SparepartRequestList.html", {
            'workshop': workshop,
            'msg': "Rated Successfully",
            "request_obj": req
        })

    return render(request, "Workshop/RateSparePart.html", {
        "workshop": workshop,
        "request_obj": req
    })

def RateSpareStore(request, rid):
    workshop = get_workshop_data(request)
    req = get_object_or_404(tbl_sparepart_request, id=rid)

    if tbl_store_rating.objects.filter(
        sparepart_request=req,
        workshop=workshop
    ).exists():
        return redirect("Workshop:SparepartRequestList")

    if request.method == "POST":
        rating = request.POST.get("rating")
        review = request.POST.get("review", "")

        tbl_store_rating.objects.create(
            sparepart_request=req,
            workshop=workshop,
            rating=rating,
            review=review
        )

        return redirect("Workshop:SparepartRequestList")

    return render(request, "Workshop/RateSpareStore.html", {
        "workshop": workshop,
        "request_obj": req
    })

def website_complaint(request):
    workshop = get_workshop_data(request)

    if request.method == "POST":
        complaint_text = request.POST.get("complaint_text")

        tbl_workshop_complaint.objects.create(
            workshop=workshop,
            complaint_text=complaint_text,
            owner=None,
            booking=None
        )
        return redirect("website_complaint")

    complaints = tbl_workshop_complaint.objects.filter(
        workshop=workshop,
        owner__isnull=True,
        booking__isnull=True
    ).order_by("-created_at")

    return render(request, "Workshop/WebsiteComplaint.html", {
        "workshop": workshop,
        "complaints": complaints
    })

def WorkshopLogout(request):
    if 'wid' in request.session:
        del request.session['wid']
    return redirect('Guest:Login')

def poster_manage(request):
    workshop = get_workshop_data(request)

    pid = request.GET.get('pid')
    poster = None

    if pid:
        poster = get_object_or_404(
            tbl_workshop_poster,
            id=pid,
            workshop=workshop
        )

    if request.method == 'POST':
        if poster:
            poster.title = request.POST['title']

            if 'background_image' in request.FILES:
                poster.background_image = request.FILES['background_image']

            if 'side_image' in request.FILES:
                poster.side_image = request.FILES['side_image']

            poster.save()
        else:
            tbl_workshop_poster.objects.create(
                workshop=workshop,
                title=request.POST['title'],
                background_image=request.FILES['background_image'],
                side_image=request.FILES.get('side_image')
            )

        return redirect('Workshop:poster_manage')

    posters = tbl_workshop_poster.objects.filter(workshop=workshop)

    return render(request, 'Workshop/PosterManage.html', {
        'workshop': workshop,
        'poster': poster,
        'posters': posters
    })

def poster_delete(request, pid):
    workshop = get_workshop_data(request)

    poster = get_object_or_404(
        tbl_workshop_poster,
        id=pid,
        workshop=workshop
    )
    poster.delete()

    return redirect('Workshop:poster_manage')

def Documentation(request):
    workshop = get_workshop_data(request)
    return render(request, 'Workshop/Documentation.html', {
        "workshop": workshop
    })



def DeleteWorkshop(request):
    if 'wid' not in request.session:
        return redirect('Guest:Login')

    workshop = tbl_workshop.objects.get(id=request.session['wid'])

    # 🔍 Check active service bookings
    active_bookings = tbl_servicebooking.objects.filter(
        workshop=workshop,
        booking_status__in=[
            tbl_servicebooking.STATUS_BOOKED,
            tbl_servicebooking.STATUS_ACCEPTED,
            tbl_servicebooking.STATUS_BILL_GENERATED,
            tbl_servicebooking.STATUS_PAID,
        ]
    ).exists()

    # ❌ Block delete if active bookings exist
    if active_bookings:
        return render(request, 'Workshop/Myprofile.html', {
            'workshop': workshop,
            'msg': "Cannot delete account. Active service bookings exist!"
        })

    # ✅ Delete workshop (CASCADE deletes all related records)
    workshop.delete()

    # ✅ Clear session completely
    request.session.flush()

    # ✅ Return login page with alert
    return render(request, 'Guest/Login.html', {
        'msg': "Workshop Account Deleted Successfully"
    })