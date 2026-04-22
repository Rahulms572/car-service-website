from django.urls import path,include
from Owner import views
app_name='Owner'
urlpatterns = [
   path('HomePage/',views.HomePage,name='HomePage'),
   path('MyProfile/',views.MyProfile,name='MyProfile'),
   path('ChangePassword/',views.ChangePassword,name='ChangePassword'),
   path('EditProfile/',views.EditProfile,name='EditProfile'),
   path('Addvehicle/', views.Addvehicle, name='Addvehicle'),
   

   path('editvehicle/<int:vid>/', views.editvehicle, name='editvehicle'),
   path('deletevehicle/<int:vid>/', views.deletevehicle, name='deletevehicle'),
   path('ajaxtype/', views.ajaxtype, name='ajaxtype'),
   path('ajaxvehiclemodel/', views.ajaxvehiclemodel, name='ajaxvehiclemodel'),
   path('ServiceBooking/', views.ServiceBooking,name='ServiceBooking'),
   path('AjaxBooking/', views.AjaxBooking,name='AjaxBooking'),
   path( 'ServiceBooking/', views.ServiceBooking,name='ServiceBooking' ),

    # AJAX: ServiceType → ServiceCategory
    path('ajax-booking/', views.AjaxBooking,name='AjaxBooking' ),

    # AJAX: ServiceCategory → Workshops
    path('ajax-workshops/', views.AjaxWorkshop,name='AjaxWorkshop'),

    # AJAX: Workshop → Location, Description, Price
    path('ajax-workshop-details/',views.AjaxWorkshopDetails,name='AjaxWorkshopDetails'),

   path('cancel-booking/<int:cid>/', views.CancelBooking, name='CancelBooking'),


 path('sparepart-requests/', views.SpareRequests, name='SpareRequests'),
path('accept-sparepart/<int:rid>/', views.AcceptRequest, name='AcceptSparePart'),
path('reject-sparepart/<int:rid>/', views.RejectRequest, name='RejectSparePart'),

  path('pay-bill/<int:bid>/', views.PayBill, name='PayBill'),

path("OwnerServiceCompleted/", views.OwnerServiceCompleted, name="OwnerServiceCompleted"),

 path("RateWorkshop/<int:booking_id>/",views.RateWorkshop,name="RateWorkshop"),

    # 📝 Submit complaint for a completed service
path("WorkshopComplaint/<int:booking_id>/",views.WorkshopComplaint,name="WorkshopComplaint"),

path("owner-website-complaint/",views.owner_website_complaint,name="owner_website_complaint"),

 path('OwnerLogout/', views.OwnerLogout, name='OwnerLogout'),

 path('About/',views.About,name='About'),

 path('Service/',views.Service,name='Service'),

 path('OwnerDelete/', views.OwnerDelete, name='OwnerDelete'),








   


   




]