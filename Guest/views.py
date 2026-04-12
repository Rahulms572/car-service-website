from django.shortcuts import render, redirect
from Admin.models import *
from Guest.models import *
from Workshop.models import *
from django.shortcuts import render
from django.http import JsonResponse  # For AJAX email validation
import re  # For email validation regex
from Guest.models import *  # Import your models
from django.shortcuts import render
from django.db.models import Avg
from Workshop.models import tbl_workshop_poster
from Owner.models import tbl_owner_website_complaint
from Workshop.models import tbl_servicetype 



def Index(request):

     # Fetch all website complaints (latest first)
    testimonials = tbl_owner_website_complaint.objects.select_related('owner').order_by('-created_at')

    # Your existing data (if already passing OVdata, stype etc.)
    OVdata = tbl_ownervehicle.objects.all()

    stype = tbl_servicetype.objects.all()

    admin = tbl_admin.objects.first()

    # Only accepted workshops
    workshops = tbl_workshop.objects.filter(workshop_status=1).order_by('-id')[:4]

    # Only accepted spare part stores
    sparestores = tbl_sparepartstore.objects.filter(sparepartstore_status=1).order_by('-id')[:4]

    posters = (
        tbl_workshop_poster.objects
        .filter(is_active=True)
        .select_related('workshop')
        .annotate(
            avg_rating=Avg('workshop__tbl_workshop_rating__rating')
        )
        .order_by('-avg_rating', '-created_at')[:5]
    )

    return render(request, 'Guest/Index.html', {
        'posters': posters,
        'workshops': workshops,
        'sparestores': sparestores,
        'admin': admin,
        'testimonials': testimonials,
        'OVdata': OVdata,
        'stype': stype,
    })

def OwnerSignUp(request):
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()
    
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('txt_name')
        email = request.POST.get('txt_email')
        contact = request.POST.get('txt_contact')
        address = request.POST.get('txt_Address')
        dob = request.POST.get('text_dob')
        place_id = tbl_place.objects.get(id=request.POST.get('sel_place')) 
        Pincode = request.POST.get('txt_PinCode')
        password = request.POST.get('text_password')
        photo = request.FILES.get('photo')
        
        # Comprehensive email validation across all user tables
        email = email.strip().lower()  # Normalize email to lowercase
        
        # Check if email exists in any user table
        email_exists = False
        user_type = ""
        
        # Check in admin table
        if tbl_admin.objects.filter(admin_email__iexact=email).exists():
            email_exists = True
            user_type = "Admin"
        
        # Check in owner table
        elif tbl_owner.objects.filter(owner_email__iexact=email).exists():
            email_exists = True
            user_type = "Owner"
        
        # Check in workshop table
        elif tbl_workshop.objects.filter(workshop_email__iexact=email).exists():
            email_exists = True
            user_type = "Workshop"
        
        # Check in sparepartstore table
        elif tbl_sparepartstore.objects.filter(sparepartstore_email__iexact=email).exists():
            email_exists = True
            user_type = "Sparepart Store"
        
        # If email already exists, show appropriate error message
        if email_exists:
            return render(request, 'Guest/OwnerSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': f'This email is already registered as a {user_type}. Please use a different email or login.',
                'form_data': request.POST  # Preserve form data
            })
        
        # Additional validation - check if email format is valid
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            return render(request, 'Guest/OwnerSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'Please enter a valid email address.',
                'form_data': request.POST
            })
        
        # Check if contact number already exists (optional)
        if tbl_owner.objects.filter(owner_contact=contact).exists():
            return render(request, 'Guest/OwnerSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This contact number is already registered. Please use a different number.',
                'form_data': request.POST
            })
        
        # If all validations pass, create new owner
        try:
            tbl_owner.objects.create(
                owner_name=name,
                owner_email=email,
                owner_contact=contact,
                owner_address=address,
                owner_dob=dob,
                place=place_id,  
                pincode=Pincode,     
                owner_photo=photo,
                owner_password=password,  # Password stored as plain text (not recommended for production)
            )
            
            return render(request, 'Guest/OwnerSignUp.html', {
                'dist': dist,
                'pla': pla,
                'msg': "Account Created Successfully! Please login to continue."
            })
            
        except Exception as e:
            return render(request, 'Guest/OwnerSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': f'An error occurred: {str(e)}',
                'form_data': request.POST
            })
    
    else:
        return render(request, 'Guest/OwnerSignUp.html', {'dist': dist, 'pla': pla})



        
        
def check_email_availability(request):
    if request.method == 'GET':
        email = request.GET.get('email', '').strip().lower()
        
        if not email:
            return JsonResponse({'exists': False, 'message': 'Email is required'})
        
        # Check across all tables
        if tbl_admin.objects.filter(admin_email__iexact=email).exists():
            return JsonResponse({'exists': True, 'user_type': 'Admin'})
        elif tbl_owner.objects.filter(owner_email__iexact=email).exists():
            return JsonResponse({'exists': True, 'user_type': 'Owner'})
        elif tbl_workshop.objects.filter(workshop_email__iexact=email).exists():
            return JsonResponse({'exists': True, 'user_type': 'Workshop'})
        elif tbl_sparepartstore.objects.filter(sparepartstore_email__iexact=email).exists():
            return JsonResponse({'exists': True, 'user_type': 'Sparepart Store'})
        else:
            return JsonResponse({'exists': False, 'user_type': None})




def WorkshopSignUp(request):
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()
    
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('txt_name')
        email = request.POST.get('txt_email')
        contact = request.POST.get('txt_contact')
        address = request.POST.get('txt_Address')
        dob = request.POST.get('text_dob')
        place_id = tbl_place.objects.get(id=request.POST.get('sel_place')) 
        Pincode = request.POST.get('txt_PinCode')
        workshop_proof = request.FILES.get('proof')
        providedcars = request.FILES.get('providedcars')
        logo = request.FILES.get('logo') 
        workshop_photo = request.FILES.get('workshop_photo')
        password = request.POST.get('text_password')
        
        # Normalize email to lowercase for case-insensitive comparison
        email = email.strip().lower()
        
        # Reuse your existing email availability check
        if tbl_admin.objects.filter(admin_email__iexact=email).exists():
            return render(request, 'Guest/WorkshopSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as an Admin. Please use a different email.',
                'form_data': request.POST
            })
        
        elif tbl_owner.objects.filter(owner_email__iexact=email).exists():
            return render(request, 'Guest/WorkshopSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as an Owner. Please use a different email.',
                'form_data': request.POST
            })
        
        elif tbl_workshop.objects.filter(workshop_email__iexact=email).exists():
            return render(request, 'Guest/WorkshopSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as a Workshop. Please use a different email or login.',
                'form_data': request.POST
            })
        
        elif tbl_sparepartstore.objects.filter(sparepartstore_email__iexact=email).exists():
            return render(request, 'Guest/WorkshopSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as a Sparepart Store. Please use a different email.',
                'form_data': request.POST
            })
        
        # Validate email format
        import re
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            return render(request, 'Guest/WorkshopSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'Please enter a valid email address.',
                'form_data': request.POST
            })
        
        # Create new workshop
        try:
            tbl_workshop.objects.create(
                workshop_name=name,
                workshop_email=email,
                workshop_contact=contact,
                workshop_address=address,
                workshop_since=dob,
                place=place_id, 
                pincode=Pincode,
                workshop_proof=workshop_proof,
                service_providedcars=providedcars, 
                workshop_logo=logo,      
                workshop_photo=workshop_photo,        
                workshop_password=password,
                workshop_status=0  # Default status (pending approval)
            )
            
            return render(request, 'Guest/WorkshopSignUp.html', {
                'dist': dist,
                'pla': pla,
                'msg': "Workshop registered successfully! Your account is pending admin approval."
            })
            
        except Exception as e:
            return render(request, 'Guest/WorkshopSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': f'Registration failed: {str(e)}',
                'form_data': request.POST
            })
    
    else:
        return render(request, 'Guest/WorkshopSignUp.html', {'dist': dist, 'pla': pla})

      
                    
def SparepartSignUp(request):
    dist = tbl_district.objects.all()
    pla = tbl_place.objects.all()
    
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('txt_name')
        email = request.POST.get('txt_email')
        contact = request.POST.get('txt_contact')
        address = request.POST.get('txt_Address')
        dob = request.POST.get('text_dob')
        place_id = tbl_place.objects.get(id=request.POST.get('sel_place')) 
        Pincode = request.POST.get('txt_PinCode')
        spareparts_proof = request.FILES.get('proof')
        logo = request.FILES.get('logo') 
        password = request.POST.get('text_password')
        
        # Normalize email to lowercase for case-insensitive comparison
        email = email.strip().lower()
        
        # Check if email already exists across all tables using your existing logic
        if tbl_admin.objects.filter(admin_email__iexact=email).exists():
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as an Admin. Please use a different email.',
                'form_data': request.POST
            })
        
        elif tbl_owner.objects.filter(owner_email__iexact=email).exists():
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as an Owner. Please use a different email.',
                'form_data': request.POST
            })
        
        elif tbl_workshop.objects.filter(workshop_email__iexact=email).exists():
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as a Workshop. Please use a different email.',
                'form_data': request.POST
            })
        
        elif tbl_sparepartstore.objects.filter(sparepartstore_email__iexact=email).exists():
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This email is already registered as a Sparepart Store. Please use a different email or login.',
                'form_data': request.POST
            })
        
        # Validate email format
        import re
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'Please enter a valid email address.',
                'form_data': request.POST
            })
        
        # Validate required fields
        if not all([name, email, contact, address, dob, place_id, Pincode, password]):
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'All required fields must be filled.',
                'form_data': request.POST
            })
        
        # Validate required files
        if not spareparts_proof:
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'Please upload store proof document.',
                'form_data': request.POST
            })
        
        if not logo:
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'Please upload store logo.',
                'form_data': request.POST
            })
        
        # Optional: Check if contact number already exists
        if tbl_sparepartstore.objects.filter(sparepartstore_contact=contact).exists():
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': 'This contact number is already registered. Please use a different number.',
                'form_data': request.POST
            })
        
        # If all validations pass, create new sparepart store
        try:
            tbl_sparepartstore.objects.create(
                sparepartstore_name=name,
                sparepartstore_email=email,
                sparepartstore_contact=contact,
                sparepartstore_address=address,
                sparepartstore_since=dob,
                place=place_id, 
                pincode=Pincode,
                sparepartstore_proof=spareparts_proof,
                sparepartstore_logo=logo,      
                sparepartstore_password=password,
                sparepartstore_status=0  # Default status (pending approval)
            )
            
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'msg': "Spare Parts Store registered successfully! Your account is pending admin approval."
            })
            
        except Exception as e:
            return render(request, 'Guest/SparepartSignUp.html', {
                'dist': dist,
                'pla': pla,
                'error_msg': f'Registration failed: {str(e)}',
                'form_data': request.POST
            })
    
    else:
        return render(request, 'Guest/SparepartSignUp.html', {'dist': dist, 'pla': pla})
           
    

def Service(request):
    # Fetch all website complaints (latest first)
    testimonials = tbl_owner_website_complaint.objects.select_related('owner').order_by('-created_at')

    # Your existing data (if already passing OVdata, stype etc.)
    OVdata = tbl_ownervehicle.objects.all()
    stype = tbl_servicetype.objects.all()

    return render(request, "Guest/Service.html", {
        "testimonials": testimonials,
        "OVdata": OVdata,
        "stype": stype,
    })
    
def About(request):
   
    # Top Admin (first one)
    admin = tbl_admin.objects.first()

    # Only accepted workshops
    workshops = tbl_workshop.objects.filter(workshop_status=1).order_by('-id')[:4]

    # Only accepted spare part stores
    sparestores = tbl_sparepartstore.objects.filter(sparepartstore_status=1).order_by('-id')[:4]

    return render(request, "Guest/About.html", {
            "admin": admin,
        "workshops": workshops,
        "sparestores": sparestores,
    })

   
def Login(request):
      if request.method == 'POST':
            email =request.POST.get('txt_email')
            password =request.POST.get('text_password')
            adminCount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
            Ownercount=tbl_owner.objects.filter(owner_email=email,owner_password=password).count()
            workshopcount=tbl_workshop.objects.filter(workshop_email=email,workshop_password=password).count()
            Sparepartscount=tbl_sparepartstore.objects.filter(sparepartstore_email=email,sparepartstore_password=password).count()
            if adminCount>0:
               adminData=tbl_admin.objects.get(admin_email=email,admin_password=password)
               request.session['aid']=adminData.id
               return redirect('Admin:AdminDashboard')
            elif Ownercount>0:
                 OwnerData=tbl_owner.objects.get(owner_email=email,owner_password=password)
                 request.session['oid']=OwnerData.id
                 return redirect('Owner:HomePage')
            elif workshopcount>0:
                 workshopData=tbl_workshop.objects.get(workshop_email=email,workshop_password=password)
                 request.session['wid']=workshopData.id
                 return redirect('Workshop:Dashboard')
            elif Sparepartscount>0:
                 SparepartsData=tbl_sparepartstore.objects.get(sparepartstore_email=email,sparepartstore_password=password)
                 request.session['sid']=SparepartsData.id
                 return redirect('Spareparts:Dashboard')
            else:
               return render(request,'Guest/Login.html',{'msg':"Invalid Login"})
            
      else:  
        return render(request,'Guest/Login.html')

    

    
def AjaxPlace(request):
    districtId=request.GET.get('did')
    placeData=tbl_place.objects.filter(district=districtId)
    return render(request,'Guest/AjaxPlace.html',{'placeData':placeData})





from django.http import JsonResponse

def check_workshop_email(request):
    """AJAX view to check if email exists in workshop table"""
    if request.method == 'GET':
        email = request.GET.get('email', '').strip().lower()
        
        if not email:
            return JsonResponse({'exists': False, 'message': 'Email is required'})
        
        # Check in workshop table
        if tbl_workshop.objects.filter(workshop_email__iexact=email).exists():
            return JsonResponse({'exists': True, 'user_type': 'Workshop'})
        else:
            return JsonResponse({'exists': False, 'user_type': None})


import random
from django.core.mail import send_mail
from django.conf import settings

def ForgotPassword(request):
    if request.method == "POST":
        email = request.POST.get("email")

        # Check if email exists in any table
        if tbl_admin.objects.filter(admin_email=email).exists():
            user_type = "admin"
        elif tbl_owner.objects.filter(owner_email=email).exists():
            user_type = "owner"
        elif tbl_workshop.objects.filter(workshop_email=email).exists():
            user_type = "workshop"
        elif tbl_sparepartstore.objects.filter(sparepartstore_email=email).exists():
            user_type = "spare"
        else:
            return render(request, "Guest/ForgotPassword.html", {"msg": "Email not registered"})

        # Generate OTP
        otp = random.randint(100000, 999999)

        # Store in session
        request.session["reset_email"] = email
        request.session["reset_otp"] = otp
        request.session["reset_type"] = user_type

        # Send Email
        send_mail(
            "Your OTP for Login",
            f"Your OTP is {otp}",
            settings.EMAIL_HOST_USER,
            [email],
        )

        return redirect("Guest:VerifyOTP")

    return render(request, "Guest/ForgotPassword.html")     

def VerifyOTP(request):
    session_otp = request.session.get("reset_otp")

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        email = request.session.get("reset_email")
        user_type = request.session.get("reset_type")

        if str(entered_otp) == str(session_otp):

            if user_type == "admin":
                user = tbl_admin.objects.get(admin_email=email)
                request.session["aid"] = user.id
                return redirect("Admin:AdminDashboard")

            elif user_type == "owner":
                user = tbl_owner.objects.get(owner_email=email)
                request.session["oid"] = user.id
                return redirect("Owner:HomePage")

            elif user_type == "workshop":
                user = tbl_workshop.objects.get(workshop_email=email)
                request.session["wid"] = user.id
                return redirect("Workshop:Dashboard")

            elif user_type == "spare":
                user = tbl_sparepartstore.objects.get(sparepartstore_email=email)
                request.session["sid"] = user.id
                return redirect("Spareparts:Dashboard")

        else:
            return render(request, "Guest/VerifyOTP.html", {
                "msg": "Invalid OTP",
                "otp_popup": session_otp
            })

    return render(request, "Guest/VerifyOTP.html", {
        "otp_popup": session_otp
    })