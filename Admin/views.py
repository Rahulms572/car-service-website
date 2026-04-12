from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from django.shortcuts import render
from django.shortcuts import render, redirect
from Admin.models import *
from Guest.models import *

from Owner.models import *
from Spareparts.models import *
from Workshop.models import *
from django.utils import timezone
from datetime import datetime
# Create your views here.

    
    # Add this helper function at the top of your views.py
def get_admin_context(request):
    admin_data = None
    if 'aid' in request.session:
        try:
            admin_data = tbl_admin.objects.get(id=request.session['aid'])
        except tbl_admin.DoesNotExist:
            pass
    return {'Admin': admin_data}



def District(request):
    context = get_admin_context(request)
    dis = tbl_district.objects.all()

    if request.method == 'POST':
        name = request.POST.get('txt_district')
        tbl_district.objects.create(district_name=name)
        return render(request, 'Admin/District.html', context | {
            'district': dis,
            'msg': "Data Inserted"
        })

    return render(request, 'Admin/District.html', context | {
        'district': dis
    })



    
def delDistrict(request, did):
    context = get_admin_context(request)
    # Get and delete the district
    tbl_district.objects.get(id=did).delete()
    
    # Get all districts for the template
    district_data = tbl_district.objects.all()
    
    # Render with success message
    return render(request, 'Admin/District.html', context | {
        'district': district_data,
        'msg': "Data Deleted"
    })


def editDistrict(request, eid):
    context = get_admin_context(request)
    editDist = tbl_district.objects.get(id=eid)
    dis = tbl_district.objects.all()

    if request.method == "POST":
        editDist.district_name = request.POST.get('txt_district')
        editDist.save()
        return render(request, 'Admin/District.html', context | {
            'district': dis,
            'msg': "Data Updated"
        })

    return render(request, 'Admin/District.html', context | {
        'editDist': editDist,
        'district': dis
    })



    
def Place(request):
    context = get_admin_context(request)
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()

    if request.method == 'POST':
        place = request.POST.get('txt_place')
        districtid = tbl_district.objects.get(
            id=request.POST.get('sel_district')
        )

        tbl_place.objects.create(
            place_name=place,
            district=districtid
        )

        return render(request, 'Admin/Place.html', context | {
            'dist': dist,
            'place': pla,
            'msg': "Data Inserted"
        })

    return render(request, 'Admin/Place.html', context | {
        'dist': dist,
        'place': pla
    })



def delPlace(request,didp):
    context = get_admin_context(request)
    pla = tbl_place.objects.all()
    dist = tbl_district.objects.all()
    
    tbl_place.objects.get(id=didp).delete()
    return render(request,'Admin/Place.html',context | {'msg':"Data Deleted",'dist':dist,'place':pla})



def editPlace(request, eidp):
    context = get_admin_context(request)
    editPl = tbl_place.objects.get(id=eidp)
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()

    if request.method == "POST":
        editPl.district = tbl_district.objects.get(
            id=request.POST.get('sel_district')
        )
        editPl.place_name = request.POST.get('txt_place')
        editPl.save()

        return render(request, 'Admin/Place.html', context | {
            'dist': dist,
            'place': pla,
            'msg': "Data Updated"
        })

    return render(request, 'Admin/Place.html', context | {
        'editPl': editPl,
        'dist': dist,
        'place': pla
    })


def AdminSignUp(request):
    context = get_admin_context(request)
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()
    
    if request.method == 'POST':
       
            # Get form data
            name = request.POST.get('txt_name')
            email = request.POST.get('txt_email')
            
          
            password = request.POST.get('text_password')
            
            photo = request.FILES.get('photo')

            
            
            tbl_admin.objects.create(
                admin_name=name,
                admin_email=email,
                
                admin_photo=photo,
                admin_password=password,
              
            )

           
            return render(request,'Admin/AdminSignUp.html',context | {'msg':"Data Inserted"})
    else:
            return render(request,'Admin/AdminSignUp.html',context | {'dist':dist,'pla':pla})


# Create your views here.
def AdminDashboard(request):
        context = get_admin_context(request)
        return render(request,'Admin/AdminDashboard.html',context)

def MyProfile(request):
    context = get_admin_context(request)
    if 'aid' not in request.session:
        return redirect('Guest:Login')  # or AdminLogin

    AdminData = tbl_admin.objects.get(id=request.session['aid'])
    return render(request, 'Admin/MyProfile.html', context | {'AdminData': AdminData})


def EditProfile(request):
    context = get_admin_context(request)
    if 'aid' not in request.session:
        return redirect('Guest/Login')

    AdminData = tbl_admin.objects.get(id=request.session['aid'])

    if request.method == 'POST':
        AdminData.admin_name = request.POST.get('txt_name')
        AdminData.admin_email = request.POST.get('txt_email')

        if 'admin_photo' in request.FILES:
            AdminData.admin_photo = request.FILES['admin_photo']

        AdminData.save()

        return render(request, 'Admin/MyProfile.html', context | {'AdminData': AdminData})
        

    return render(request, 'Admin/EditProfile.html', context | {'AdminData': AdminData})

    

def ChangePassword(request):
    context = get_admin_context(request)
    AdminData = tbl_admin.objects.get(id=request.session['aid'])
    adminpassword = AdminData.admin_password

    if request.method == 'POST':
        oldpassword = request.POST.get('txt_oldpassword')
        newpassword = request.POST.get('txt_newpassword')
        retypepassword = request.POST.get('txt_retypepassword')

        if oldpassword == adminpassword:

            if oldpassword == newpassword:
                return render(
                    request,
                    'Admin/MyProfile.html',
                    {'msg': "You cannot use previous password"}
                )

            if newpassword == retypepassword:
                AdminData.admin_password = newpassword
                AdminData.save()
                return render(
                    request,
                    'Admin/MyProfile.html',
                    {'msg': "Password Updated Successfully"}
                )
            else:
                return render(
                    request,
                    'Admin/ChangePassword.html',
                    {'msg': "New password and Retype password do not match"}
                )
        else:
            return render(
                request,
                'Admin/ChangePassword.html',
                {'msg': "Old password incorrect"}
            )

    return render(request, 'Admin/ChangePassword.html', context)

def Viewworkshop(request):
    context = get_admin_context(request)
    WorkshopData = tbl_workshop.objects.all()
    return render(request,'Admin/Viewworkshop.html',context |{'WorkshopData':WorkshopData})

def ViewsAcceptworkshop(request,acid):
    context = get_admin_context(request)
    accept=tbl_workshop.objects.get(id=acid)
    accept.workshop_status=1
    accept.save()
    return render(request,'Admin/Viewworkshop.html',context |{'msg':"accepted"})

def ViewsRejectworkshop(request,rid):
    context = get_admin_context(request)
    reject=tbl_workshop.objects.get(id=rid)
    reject.workshop_status=2
    reject.save()
    
    return render(request,'Admin/Viewworkshop.html',context |{'msg':"rejected"})

def Viewssparepart(request):
    context = get_admin_context(request)
    SparepartsData = tbl_sparepartstore.objects.all()
    return render(request,'Admin/Viewsparepart.html',context |{'SparepartsData':SparepartsData})

def ViewsAcceptSparepart(request,acid):
    context = get_admin_context(request)
    acceptS=tbl_sparepartstore.objects.get(id=acid)
    acceptS.sparepartstore_status=1
    acceptS.save()
    return render(request,'Admin/Viewsparepart.html',context |{'msg':"accepted"})

def ViewsRejectSparepart(request,rid):
    context = get_admin_context(request)
    rejectS=tbl_sparepartstore.objects.get(id=rid)
    rejectS.sparepartstore_status=2
    rejectS.save()
    return render(request,'Admin/Viewsparepart.html',context |{'msg':"Reject"})

def ViewOwnerlist(request):
    context = get_admin_context(request)
    OwnerData= tbl_owner.objects.all()
    return render(request,'Admin/ViewOwnerlist.html',context |{'OwnerData':OwnerData})



def Vehiclebrand(request):
    context = get_admin_context(request)
    branddata = tbl_vehiclebrand.objects.all()

    if request.method == 'POST':
        name = request.POST.get('txt_brandname')
        tbl_vehiclebrand.objects.create(vehiclebrand_name=name)  # ✅ MATCHED
        return redirect('Admin:Vehiclebrand')

    return render(request, 'Admin/Vehiclebrand.html', context | {'brand': branddata})


def deleteVehiclebrand(request, bid):
    context = get_admin_context(request)
    tbl_vehiclebrand.objects.get(id=bid).delete()
    return render(request, 'Admin/Vehiclebrand.html', context | {'msg': 'Brand deleted successfully'})


def editVehiclebrand(request, bid):
    context = get_admin_context(request)
    editbrand = tbl_vehiclebrand.objects.get(id=bid)
    branddata = tbl_vehiclebrand.objects.all()

    if request.method == 'POST':
        editbrand.vehiclebrand_name = request.POST.get('txt_brandname')  # ✅ MATCHED
        editbrand.save()
        return redirect('Admin:Vehiclebrand')

    return render(request, 'Admin/Vehiclebrand.html', context | {
        'editbrand': editbrand,
        'brand': branddata
    })


def Vehicletype(request):
    context = get_admin_context(request)
    branddata = tbl_vehiclebrand.objects.all()
    typedata = tbl_vehicletype.objects.select_related('vehiclebrand').all()

    if request.method == 'POST':
        name = request.POST.get('txt_type')
        brand = tbl_vehiclebrand.objects.get(
            id=request.POST.get('sel_brand')
        )
        tbl_vehicletype.objects.create(
            vehicletype_name=name,
            vehiclebrand=brand
        )
        return redirect('Admin:Vehicletype')

    return render(request, 'Admin/Vehicletype.html', context | {
        'brand': branddata,
        'type': typedata
    })


def deleteVehicletype(request, tid):
    context = get_admin_context(request)
    tbl_vehicletype.objects.get(id=tid).delete()
    return render(request, 'Admin/Vehicletype.html', context | {'msg': 'Type deleted successfully'})


def editVehicletype(request, tid):
    context = get_admin_context(request)
    edittype = tbl_vehicletype.objects.get(id=tid)
    branddata = tbl_vehiclebrand.objects.all()
    typedata = tbl_vehicletype.objects.all()

    if request.method == 'POST':
        edittype.vehicletype_name = request.POST.get('txt_type')
        edittype.vehiclebrand = tbl_vehiclebrand.objects.get(
            id=request.POST.get('sel_brand')
        )
        edittype.save()
        return redirect('Admin:VehicleType')

    return render(request, 'Admin/Vehicletype.html', context | {
        'edittype': edittype,
        'brand': branddata,
        'type': typedata
    })




def Vehiclemodel(request):
    context = get_admin_context(request)
    branddata = tbl_vehiclebrand.objects.all()
    typedata = tbl_vehicletype.objects.all()
    modeldata = tbl_vehiclemodel.objects.select_related(
        'vehicletype__vehiclebrand'
    ).all()

    if request.method == 'POST':
        tbl_vehiclemodel.objects.create(
            vehiclemodel_name=request.POST.get('txt_model'),
            vehiclemodel_enginetype=request.POST.get('txt_enginetype'),
           
            vehiclemodel_transmission=request.POST.get('txt_transmission'),
           
        
           
            vehiclemodel_carphoto=request.FILES.get('car_photo'),
            vehicletype_id=request.POST.get('sel_type')
        )
        return redirect('Admin:Vehiclemodel')

    return render(request, 'Admin/Vehiclemodel.html', context | {
        'brand': branddata,
        'type': typedata,
        'model': modeldata
    })


def deletevehiclemodel(request, vid):
    context = get_admin_context(request)
    tbl_vehiclemodel.objects.filter(id=vid).delete()
    return render(request, 'Admin/Vehiclemodel.html', context | {'msg': 'Model deleted successfully'})

def editvehiclemodel(request, vid):
    context = get_admin_context(request)
    vm = tbl_vehiclemodel.objects.get(id=vid)

    branddata = tbl_vehiclebrand.objects.all()
    typedata = tbl_vehicletype.objects.all()
    modeldata = tbl_vehiclemodel.objects.all()

    if request.method == 'POST':
        vm.vehiclemodel_name = request.POST.get('txt_model')
        vm.vehiclemodel_enginetype = request.POST.get('txt_enginetype')
       
        vm.vehiclemodel_transmission = request.POST.get('txt_transmission')
      
        vm.vehicletype_id = request.POST.get('sel_type')

       
      
        if 'car_photo' in request.FILES:
            vm.vehiclemodel_carphoto = request.FILES['car_photo']

        vm.save()
        return redirect('Admin:Vehiclemodel')

    return render(request, 'Admin/Vehiclemodel.html', context | {
        'editvehiclemodel': vm,
        'brand': branddata,
        'type': typedata,
        'model': modeldata
    })

def ajaxtype(request):
    bid = request.GET.get('bid')
    data = tbl_vehicletype.objects.filter(vehiclebrand_id=bid)
    return render(request, 'Admin/AjaxVehicletype.html', {'plc': data})



def ServiceType(request):
    context = get_admin_context(request)
    servicetype=tbl_servicetype.objects.all()
    if request.method=='POST':
        ST=request.POST.get('txt_service')
        tbl_servicetype.objects.create(servicetype_name=ST)
        return render(request,'Admin/ServiceType.html', context | {'msg':"Data Inserted"})
    else:
        return render(request,'Admin/ServiceType.html', context | {'servicetype':servicetype})
    
def delServiceType(request, did):
    context = get_admin_context(request)
    # Get and delete the district
    tbl_servicetype.objects.get(id=did).delete()
    
    # Get all districts for the template
    ST_data = tbl_servicetype.objects.all()
    
    # Render with success message
    return render(request, 'Admin/Servicetype.html', context | {
        'ST': ST_data,
        'msg': "Data Deleted"
    })

def editServiceType(request,eid):
    context = get_admin_context(request)
    editST=tbl_servicetype.objects.get(id=eid)
    ST=tbl_servicetype.objects.all()
    if request.method == "POST":
        name=request.POST.get('txt_service')
        editST.servicetype_name=name
        editST.save()
        return render(request,'Admin/Servicetype.html', context | {'msg':"Data Updated"})
    else:
        return render(request,'Admin/Servicetype.html', context | {'editST':editST,'ST':ST})    
    

def ServiceCategory(request):
    context = get_admin_context(request)
    ST = tbl_servicetype.objects.all()
    SC = tbl_servicecategory.objects.all()

    if request.method == 'POST':
        name = request.POST.get('txt_servicecategory')
        discrip=request.POST.get('txt_servicediscrip')
        servicetype_id = request.POST.get('sel_ServiceType')


        # ✅ prevent id=''
        if not servicetype_id or not name:
            return render(request, 'Admin/ServiceCategory.html', {
                'msg': "Please fill all fields",
                'ST': ST,
                'SC': SC
            })

        servicetype = tbl_servicetype.objects.get(id=servicetype_id)

        tbl_servicecategory.objects.create(
            servicecategory_name=name,
            servicecategory_dis=discrip,
            servicetype=servicetype
        )

        return render(request, 'Admin/ServiceCategory.html', context | {
            'msg': "Data Inserted",
            'ST': ST,
            'SC': SC
        })

    return render(request, 'Admin/ServiceCategory.html', context | {
        'ST': ST,
        'SC': SC
    })


def delServiceCategory(request, didp):
    context = get_admin_context(request)
    tbl_servicecategory.objects.filter(id=didp).delete()

    ST = tbl_servicetype.objects.all()
    SC = tbl_servicecategory.objects.all()

    return render(request, 'Admin/ServiceCategory.html', context | {
        'msg': "Data Deleted",
        'ST': ST,
        'SC': SC
    })


def editServiceCategory(request, eidp):
    context = get_admin_context(request)
    ST = tbl_servicetype.objects.all()
    SC = tbl_servicecategory.objects.all()

    editST = tbl_servicecategory.objects.get(id=eidp)

    if request.method == "POST":
        servicetype_id = request.POST.get('sel_ServiceType')
        discrip=request.POST.get('txt_servicediscrip')
        name = request.POST.get('txt_servicecategory')

        if not servicetype_id or not name:
            return render(request, 'Admin/ServiceCategory.html', context | {
                'msg': "Please fill all fields",
                'ST': ST,
                'SC': SC,
                'editST': editST
            })

        servicetype = tbl_servicetype.objects.get(id=servicetype_id)

        # ✅ correct field assignments
        editST.servicetype = servicetype
        editST.servicecategory_name = name
        editST.servicecategory_dis=discrip
        editST.save()

        return render(request, 'Admin/ServiceCategory.html', context | {
            'msg': "Data Updated",
            'ST': ST,
            'SC': SC
        })

    return render(request, 'Admin/ServiceCategory.html', context | {
        'editST': editST,
        'ST': ST,
        'SC': SC
    })

def SpareCategoryAdd(request):
    context = get_admin_context(request)
    model = tbl_vehiclemodel.objects.all()
    spcate = tbl_spcategory.objects.all()

    if request.method == 'POST':
        subcat = request.POST.get('txt_spcategory')
        vehiclemodel = tbl_vehiclemodel.objects.get(
            id=request.POST.get('sel_model')
        )

        tbl_spcategory.objects.create(
            spcategory_name=subcat,
            vehiclemodel=vehiclemodel
        )

        return render(
            request,
            'Admin/SpareCategoryAdd.html',
            context | {
                'msg': "Data Inserted",
                'model': model,
                'spcate': spcate
            }
        )

    return render(
        request,
        'Admin/SpareCategoryAdd.html',
        context | {
            'model': model,
            'spcate': spcate
        }
    )

    

        
def delSpcategory(request,didsp):
    context = get_admin_context(request)
    subcat = tbl_spcategory.objects.all()
    vehicle = tbl_vehiclemodel.objects.all()
    tbl_spcategory.objects.get(id=didsp).delete()
    return render(request,'Admin/SpareCategoryAdd.html', context | {'msg':"Data Deleted",'vehicle':vehicle,'subcat':subcat})

def editSpcategory(request,eidsp):
    context = get_admin_context(request)
    editSpcate=tbl_spcategory.objects.get(id=eidsp)
    model = tbl_vehiclemodel.objects.all()  # Get all categories
 
    subcat =tbl_spcategory.objects.all()
    if request.method == "POST":
        vehiclemodelid = tbl_vehiclemodel.objects.get(id=request.POST.get('sel_model'))
        name=request.POST.get('txt_spcategory')
        editSpcate.vehiclemodel_id = vehiclemodelid
        editSpcate.spcategory_name=name
        editSpcate.save()
        return render(request,'Admin/SpareCategoryAdd.html', context | {'msg':"Data Updated",'model':model,'subcat':subcat})
    else:
        return render(request,'Admin/SpareCategoryAdd.html', context | {'editSpcate':editSpcate,'model':model,'subcat':subcat})
    




def SpSubCategoryAdd(request):
    context = get_admin_context(request)
    spcate = tbl_spcategory.objects.all()
    spsubcat=tbl_spsubcategory.objects.all()

    if request.method == 'POST':
        subcat = request.POST.get('txt_spsubcategory')
        spcategory = tbl_spcategory.objects.get(
            id=request.POST.get('sel_spcategory')
        )

        tbl_spsubcategory.objects.create(
            spsubcategory_name=subcat,
            spcategory=spcategory
        )

        return render(
            request,
            'Admin/SpareSubCategoryAdd.html',
            context | {
                'msg': "Data Inserted",
                'spsubcat': spsubcat,
                'spcate': spcate
            }
        )

    return render(
        request,
        'Admin/SpareSubCategoryAdd.html',
        context | {
            'spsubcat': spsubcat,
            'spcate': spcate
        }
    )

    

        
def delSpSubcategory(request,didsps):
    context = get_admin_context(request)
    subcat = tbl_spcategory.objects.all()
    spsubcat=tbl_spsubcategory.objects.all()
    tbl_spsubcategory.objects.get(id=didsps).delete()
    return render(request,'Admin/SpareSubCategoryAdd.html', context | {'msg':"Data Deleted",'spsubcat':spsubcat,'subcat':subcat})

def editSpSubcategory(request,eidsps):
    context = get_admin_context(request)
    editSpscate=tbl_spsubcategory.objects.get(id=eidsps)
    spcate = tbl_spcategory.objects.all()  # Get all categories
 
    subcat =tbl_spsubcategory.objects.all()
    if request.method == "POST":
        spcateid = tbl_spcategory.objects.get(id=request.POST.get('sel_spcategory'))
        name=request.POST.get('txt_spsubcategory')
        editSpscate.spcategory_id = spcateid
        editSpscate.spsubcategory_name=name
        editSpscate.save()
        return render(request,'Admin/SpareSubCategoryAdd.html', context | {'msg':"Data Updated",'spcate':spcate,'subcat':subcat})
    else:
        return render(request,'Admin/SpareSubCategoryAdd.html', context | {'editSpscate':editSpscate,'spcate':spcate,'subcat':subcat})
    

def SpBrandAdd(request):
    context = get_admin_context(request)
    brands = tbl_spbrand.objects.all()

    if request.method == "POST":
        tbl_spbrand.objects.create(
            brand_name=request.POST.get('txt_brandname'),
            brand_description=request.POST.get('txt_description'),
            brand_logo=request.FILES.get('brand_logo')
        )
        return redirect('Admin:SpBrandAdd')

    return render(request, 'Admin/SpBrandAdd.html', context | {'brands': brands})



def DelSpBrand(request, id):
    context = get_admin_context(request)
    tbl_spbrand.objects.filter(id=id).delete()
    return redirect('Admin:SpBrandAdd')





def admin_view_complaints(request):
    context = get_admin_context(request)

    # Handle reply submission
    if request.method == "POST":
        ctype = request.POST.get("ctype")
        cid = request.POST.get("cid")
        reply = request.POST.get("reply")

        if ctype == "owner":
            comp = get_object_or_404(tbl_owner_website_complaint, id=cid)
            comp.reply_text = reply
            comp.status = 1
            comp.save()

        elif ctype == "store":
            comp = get_object_or_404(tbl_sparepartstore_complaint, id=cid)
            comp.reply = reply
            comp.complaint_status = 1
            comp.save()

        elif ctype == "workshop":
            comp = get_object_or_404(tbl_workshop_complaint, id=cid)
            comp.reply_text = reply
            comp.status = 1
            comp.save()

        return redirect("Admin:admin_view_complaints")


    complaints = []

    # Owner complaints
    for c in tbl_owner_website_complaint.objects.all():
        complaints.append({
            "id": c.id,
            "type": "Owner",
            "ctype": "owner",
            "name": c.owner.owner_name,
            "complaint": c.complaint_text,
            "reply": c.reply_text,
            "status": c.status,
            "date": c.created_at
        })

    return render(request, "Admin/AdminviewComplaints.html", context | {
        "complaints": complaints })

# Sparepart store complaints
 

    for c in tbl_sparepartstore_complaint.objects.all():
            complaints.append({
                "id": c.id,
                "type": "Sparepart Store",
                "ctype": "store",
                "name": str(c.sparepartstore.sparepartstore_name),
                "complaint": f"{c.complaint_title} - {c.complaint_content}",
                "reply": c.reply,
                "status": c.complaint_status,
                "date": timezone.make_aware(
                    datetime.combine(c.complaint_date, datetime.min.time())
                )
            })



    # Workshop complaints
    for c in tbl_workshop_complaint.objects.all():
        complaints.append({
            "id": c.id,
            "type": "Workshop",
            "ctype": "workshop",
            "name": c.workshop.workshop_name,
            "complaint": c.complaint_text,
            "reply": c.reply_text,
            "status": c.status,
            "date": c.created_at
        })

    complaints.sort(key=lambda x: x["date"], reverse=True)

    return render(request, "Admin/AdminviewComplaints.html", {
        "complaints": complaints
    })



def AdminLogout(request):
    if 'aid' in request.session:
        del request.session['aid']
    return redirect('Guest:Login')


def Documentation(request):
    context = get_admin_context(request)
    
    return render(request, 'Admin/Documentation.html', context)



def DeleteAdmin(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')

    admin = tbl_admin.objects.get(id=request.session['aid'])

    # Delete admin
    admin.delete()

    # Clear session fully
    request.session.flush()

    # Return login page with alert
    return render(request, 'Guest/Login.html', {
        'msg': "Admin Account Deleted Successfully"
    })