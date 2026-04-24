from django.shortcuts import render
from django.shortcuts import render, redirect
from django.shortcuts import render, redirect, get_object_or_404
from Admin.models import *
from Guest.models import *
from Spareparts.models import *
from Workshop.models import *
from django.http import JsonResponse
from Owner.models import *


from django.http import JsonResponse

def get_categories(request):
    model_id = request.GET.get('model_id')
    categories = tbl_spcategory.objects.filter(vehiclemodel_id=model_id).values('id', 'spcategory_name')
    return JsonResponse(list(categories), safe=False)


def get_subcategories(request):
    category_id = request.GET.get('category_id')
    subcategories = tbl_spsubcategory.objects.filter(spcategory_id=category_id).values('id', 'spsubcategory_name')
    return JsonResponse(list(subcategories), safe=False)

from .models import tbl_sparepart
# Create your views here.
def Dashboard(request):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    # Get notification count (new orders with status = ORDERED = 3)
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepart__sparepartstore_id=request.session['sid'],  # Through sparepart relation
        status=3  # STATUS_ORDERED
    ).count()
    
    return render(request, 'Spareparts/Dashboard.html', {
        'SparepartsData': SparepartsData,
        'new_orders_count': new_orders_count,
        'has_new_orders': new_orders_count > 0  # This will be True when count > 0
    })

def Myprofile(request):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    # Get notification count
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3
    ).count()
    
    return render(request, 'Spareparts/Myprofile.html', {
        'SparepartsData': SparepartsData,
        'new_orders_count': new_orders_count,
        'has_new_orders': new_orders_count > 0
    })

def Editprofile(request):
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    # Get notification count
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3
    ).count()

    if request.method == 'POST':
        SparepartsData.sparepartstore_name = request.POST.get('txt_name')
        SparepartsData.sparepartstore_email = request.POST.get('txt_email')
        SparepartsData.sparepartstore_contact = request.POST.get('txt_contact')
        SparepartsData.sparepartstore_address = request.POST.get('txt_address')
        SparepartsData.place = tbl_place.objects.get(id=request.POST.get('sel_place'))

        # HANDLE FILE UPDATES
        if 'sparepartstore_logo' in request.FILES:
            SparepartsData.sparepartstore_logo = request.FILES['sparepartstore_logo']

        if 'sparepartstore_proof' in request.FILES:
            SparepartsData.sparepartstore_proof = request.FILES['sparepartstore_proof']

        # SAVE ALWAYS
        SparepartsData.save()

        return render(
            request,
            'Spareparts/Myprofile.html',
            {
                'SparepartsData': SparepartsData,
                'msg': "Data Updated Successfully",
                'new_orders_count': new_orders_count,
                'has_new_orders': new_orders_count > 0
            }
        )

    return render(request, 'Spareparts/Editprofile.html', {
        'SparepartsData': SparepartsData,
        'dist': dist,
        'pla': pla,
        'new_orders_count': new_orders_count,
        'has_new_orders': new_orders_count > 0
    })

def Changepassword(request):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    sparepartstorepassword = SparepartsData.sparepartstore_password
    
    # Get notification count
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3
    ).count()

    if request.method == 'POST':
        oldpassword = request.POST.get('txt_oldpassword')
        newpassword = request.POST.get('txt_newpassword')
        retypepassword = request.POST.get('txt_retypepassword')

        if oldpassword == sparepartstorepassword:

            if oldpassword == newpassword:
                return render(
                    request,
                    'Spareparts/ChangePassword.html',
                    {
                        'SparepartsData': SparepartsData,
                        'msg': "You cannot use previous password",
                        'new_orders_count': new_orders_count,
                        'has_new_orders': new_orders_count > 0
                    }
                )

            if newpassword == retypepassword:
                SparepartsData.sparepartstore_password = newpassword
                SparepartsData.save()
                return render(
                    request,
                    'Spareparts/Myprofile.html',
                    {
                        'SparepartsData': SparepartsData,
                        'msg': "Password Updated Successfully",
                        'new_orders_count': new_orders_count,
                        'has_new_orders': new_orders_count > 0
                    }
                )
            else:
                return render(
                    request,
                    'Spareparts/Changepassword.html',
                    {
                        'SparepartsData': SparepartsData,
                        'msg': "New password and Retype password do not match",
                        'new_orders_count': new_orders_count,
                        'has_new_orders': new_orders_count > 0
                    }
                )
        else:
            return render(
                request,
                'Spareparts/Changepassword.html',
                {
                    'SparepartsData': SparepartsData,
                    'msg': "Old password incorrect",
                    'new_orders_count': new_orders_count,
                    'has_new_orders': new_orders_count > 0
                }
            )

    return render(request, 'Spareparts/Changepassword.html', {
        'SparepartsData': SparepartsData,
        'new_orders_count': new_orders_count,
        'has_new_orders': new_orders_count > 0
    })

def SparePartAdd(request, eid=None):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])

    if SparepartsData.sparepartstore_status != 1:
        return render(request, 'Spareparts/SparePartAdd.html', {
            'SparepartsData': SparepartsData,
            'not_approved': True
        })
    
    # Get notification count
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3
    ).count()
    
    models = tbl_vehiclemodel.objects.all()
    categories = tbl_spcategory.objects.none()   # initially empty
    subcategories = tbl_spsubcategory.objects.none()  # initially empty
    brands = tbl_spbrand.objects.all()
    parts = tbl_sparepart.objects.filter(sparepartstore=SparepartsData)

    part = None
    if eid:
        part = tbl_sparepart.objects.get(id=eid)

        # 🔥 IMPORTANT: Load related categories & subcategories for edit mode
        categories = tbl_spcategory.objects.filter(
            vehiclemodel=part.vehiclemodel
        )

        subcategories = tbl_spsubcategory.objects.filter(
            spcategory=part.spcategory
    )

    if request.method == "POST":

        if SparepartsData.sparepartstore_status != 1:
          return render(request, 'Spareparts/SparePartAdd.html', {
            'SparepartsData': SparepartsData,
            'msg': "Your store is not approved by admin yet.",
            'not_approved': True
        })
        vehiclemodel = tbl_vehiclemodel.objects.get(id=request.POST.get('sel_model'))

        category = tbl_spcategory.objects.get(
            id=request.POST.get('sel_category'),
            vehiclemodel=vehiclemodel
        )

        subcategory = tbl_spsubcategory.objects.get(
            id=request.POST.get('sel_subcategory'),
            spcategory=category
        )
        brand = tbl_spbrand.objects.get(id=request.POST.get('sel_brand'))

        if part:
            # EDIT MODE

            part.vehiclemodel = vehiclemodel
            part.spcategory = category
            part.spsubcategory = subcategory
            part.brand = brand
            part.part_name = request.POST.get('txt_partname')
            part.part_number = request.POST.get('txt_partnumber')
            part.price = float(request.POST.get('txt_price'))
            part.stock = int(request.POST.get('txt_stock'))  # 🔥 You forgot stock update
            part.description = request.POST.get('txt_description')

            # Update image only if new image uploaded
            if request.FILES.get('part_image'):
                part.image = request.FILES.get('part_image')

            part.save()

            return redirect('Spareparts:SparePartAdd')

        else:
            # ADD MODE
            tbl_sparepart.objects.create(
                vehiclemodel=vehiclemodel,
                sparepartstore=SparepartsData, 
                spcategory=category,
                spsubcategory=subcategory,
                brand=brand,
                part_name=request.POST.get('txt_partname'),
                part_number=request.POST.get('txt_partnumber'),
                price=request.POST.get('txt_price'),
                stock=request.POST.get('txt_stock'),
                description=request.POST.get('txt_description'),
                image=request.FILES.get('part_image')
            )
            msg = "Spare part added successfully"

        return render(request, 'Spareparts/SparePartAdd.html', {
            'SparepartsData': SparepartsData,
            'models': models,
            'categories': categories,
            'subcategories': subcategories,
            'brands': brands,
            'parts': parts,
            'msg': msg,
            'new_orders_count': new_orders_count,
            'has_new_orders': new_orders_count > 0
        })

    return render(request, 'Spareparts/SparePartAdd.html', {
        'SparepartsData': SparepartsData,
        'models': models,
        'categories': categories,
        'subcategories': subcategories,
        'brands': brands,
        'parts': parts,
        'part': part,
        'new_orders_count': new_orders_count,
        'has_new_orders': new_orders_count > 0
    })

def DelSparePart(request, id):
    tbl_sparepart.objects.filter(id=id).delete()
    return redirect('Spareparts:SparePartAdd')

def AddStock(request, id):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    # Get notification count
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3
    ).count()
    
    part = tbl_sparepart.objects.get(id=id)

    if request.method == "POST":
        add_qty = int(request.POST['txt_stock'])
        part.stock += add_qty
        part.save()
        return redirect('Spareparts:SparePartAdd')

    return render(request, 'Spareparts/AddStock.html', {
        'SparepartsData': SparepartsData,
        'part': part,
        'new_orders_count': new_orders_count,
        'has_new_orders': new_orders_count > 0
    })

def ViewBookings(request):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    # Get notification count (you might want to reset this when viewing bookings)
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3
    ).count()
    
    orders = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status__in=[
            tbl_sparepart_request.STATUS_ORDERED,
            tbl_sparepart_request.STATUS_PACKED,
            tbl_sparepart_request.STATUS_SHIPED,
            tbl_sparepart_request.STATUS_OUTFORDELIVERY,
            tbl_sparepart_request.STATUS_ORDERDELIVERED,
            tbl_sparepart_request.STATUS_NOT_SUITABLE,
            tbl_sparepart_request.STATUS_RETURNED,
        ]
    ).order_by("-request_date")

    return render(request, "Spareparts/ViewBooking.html", {
        "SparepartsData": SparepartsData,
        "orders": orders,
        "new_orders_count": new_orders_count,
        "has_new_orders": new_orders_count > 0
    })

def UpdateSpareStatus(request, rid, status):
    req = get_object_or_404(tbl_sparepart_request, id=rid)

    # Supplier actions: normal flow
    if req.status == tbl_sparepart_request.STATUS_ORDERED and status == tbl_sparepart_request.STATUS_PACKED:
        req.status = tbl_sparepart_request.STATUS_PACKED
        req.remarks = "Packed"

    elif req.status == tbl_sparepart_request.STATUS_PACKED and status == tbl_sparepart_request.STATUS_SHIPED:
        req.status = tbl_sparepart_request.STATUS_SHIPED
        req.remarks = "Shipped"

    elif req.status == tbl_sparepart_request.STATUS_SHIPED and status == tbl_sparepart_request.STATUS_OUTFORDELIVERY:
        req.status = tbl_sparepart_request.STATUS_OUTFORDELIVERY
        req.remarks = "Out for delivery"

    elif req.status == tbl_sparepart_request.STATUS_OUTFORDELIVERY and status == tbl_sparepart_request.STATUS_ORDERDELIVERED:
        req.status = tbl_sparepart_request.STATUS_ORDERDELIVERED
        req.remarks = "Delivered"

    # Workshop installs delivered parts
    elif req.status == tbl_sparepart_request.STATUS_ORDERDELIVERED and status == tbl_sparepart_request.STATUS_INSTALLED:
        req.status = tbl_sparepart_request.STATUS_INSTALLED
        req.remarks = "Installed"

    # ✅ NEW: Handle Return Flow
    elif req.status == tbl_sparepart_request.STATUS_NOT_SUITABLE and status == tbl_sparepart_request.STATUS_RETURNED:
        # Sparepart returned by workshop
        req.status = tbl_sparepart_request.STATUS_RETURNED
        req.remarks = "Returned to Store / Received"

    elif req.status == tbl_sparepart_request.STATUS_RETURNED and status == tbl_sparepart_request.STATUS_PACKED:
        # Re-send replacement automatically
        req.status = tbl_sparepart_request.STATUS_PACKED
        req.remarks = "Replacement Re-Sent"

    req.save()
    return redirect("Spareparts:ViewBookings")

def ReturnedItems(request):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    # Get notification count
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3
    ).count()
    
    items = tbl_sparepart_request.objects.filter(
        status=tbl_sparepart_request.STATUS_NOT_SUITABLE
    )
    return render(request, "Store/ReturnedItems.html", {
        "SparepartsData": SparepartsData,
        "items": items,
        'new_orders_count': new_orders_count,
        'has_new_orders': new_orders_count > 0
    })

def AcceptReturn(request, id):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    req = tbl_sparepart_request.objects.get(id=id)

    req.status = tbl_sparepart_request.STATUS_RETURNED
    req.save()

    # Optional: increase stock
    spare = req.sparepart
    spare.stock += req.quantity
    spare.save()

    return redirect("Store:ReturnedItems")

def SparepartStoreComplaint(request):
    # Get sparepartstore id from session
    sid = request.session.get('sid')

    if not sid:
        # Not logged in
        return redirect('Guest:Login')

    # Get sparepartstore object
    sparepartstore = get_object_or_404(tbl_sparepartstore, id=sid)
    SparepartsData = sparepartstore
    
    # Get notification count
    new_orders_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=sid,
        status=3
    ).count()

    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        # Create the complaint
        tbl_sparepartstore_complaint.objects.create(
            sparepartstore=sparepartstore,
            complaint_title=title,
            complaint_content=content
        )

        # Get updated complaints list after submission
        complaints = tbl_sparepartstore_complaint.objects.filter(
            sparepartstore=sparepartstore
        ).order_by("-complaint_date")

        return render(
            request,
            "Spareparts/SparepartStoreComplaint.html",
            {
                'SparepartsData': SparepartsData,
                'msg': "Complaint submitted successfully!",
                "complaints": complaints,
                'new_orders_count': new_orders_count,
                'has_new_orders': new_orders_count > 0
            }
        )

    # GET request - Get all complaints by this store
    complaints = tbl_sparepartstore_complaint.objects.filter(
        sparepartstore=sparepartstore
    ).order_by("-complaint_date")

    return render(
        request,
        "Spareparts/SparepartStoreComplaint.html",
        {
            "SparepartsData": SparepartsData,
            "complaints": complaints,
            'new_orders_count': new_orders_count,
            'has_new_orders': new_orders_count > 0
        }
    )

def SparepartsLogout(request):
    if 'sid' in request.session:
        del request.session['sid']
    return redirect('Guest:Login')

def get_new_orders_count(request):
    """AJAX endpoint to get new spare part orders count"""
    if 'sid' not in request.session:
        return JsonResponse({'count': 0})
    
    # Count orders with status = ORDERED (3)
    new_count = tbl_sparepart_request.objects.filter(
        sparepartstore_id=request.session['sid'],
        status=3  # STATUS_ORDERED
    ).count()
    
    return JsonResponse({'count': new_count})

def Documentation(request):
    SparepartsData = tbl_sparepartstore.objects.get(id=request.session['sid'])
    
    return render(request, 'Spareparts/Documentation.html', {
        "SparepartsData": SparepartsData
    })


def DeleteStore(request):
    if 'sid' not in request.session:
        return redirect('Guest:Login')

    store = tbl_sparepartstore.objects.get(id=request.session['sid'])

    # 🔍 Check active sparepart requests
    active_requests = tbl_sparepart_request.objects.filter(
        sparepartstore=store,
        status__in=[
            tbl_sparepart_request.STATUS_PENDING,
            tbl_sparepart_request.STATUS_APPROVED,
            tbl_sparepart_request.STATUS_ORDERED,
            tbl_sparepart_request.STATUS_PACKED,
            tbl_sparepart_request.STATUS_SHIPED,
            tbl_sparepart_request.STATUS_OUTFORDELIVERY,
        ]
    ).exists()

    # ❌ Block delete if active orders exist
    if active_requests:
        return render(request, 'Spareparts/Myprofile.html', {
            'SparepartsData': store,
            'msg': "Cannot delete account. Active orders exist!"
        })

    # ✅ Delete store (CASCADE deletes related records)
    store.delete()

    # ✅ Clear session fully
    request.session.flush()

    # ✅ Return login with alert
    return render(request, 'Guest/Login.html', {
        'msg': "Sparepart Store Account Deleted Successfully"
    })