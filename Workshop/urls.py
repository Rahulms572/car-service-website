from django.urls import path,include
from django.shortcuts import render,redirect
from Workshop import views

app_name='Workshop'
urlpatterns = [
    path('Dashboard/',views.Dashboard,name='Dashboard'),
    path('Myprofile/',views.Myprofile,name='Myprofile'),
    path('Editprofile/',views.Editprofile,name='Editprofile'),
    path('Changepassword/',views.Changepassword,name='Changepassword'),
    path('MyService/',views.MyService,name='MyService'),
    path('AjaxMyService/',views.AjaxMyService,name='AjaxMyService'),
    path('MyService/', views.MyService, name='MyService'),
    path('Changemyservice/<int:emy>/', views.Changemyservice, name='Changemyservice'),
    path('deletemyservice/<int:dmy>/', views.deletemyservice, name='deletemyservice'),
    path('BookingAlert',views.BookingAlert,name='BookingAlert'),
    path('accept-booking/<int:bid>/', views.AcceptBooking, name='AcceptBooking'),
    path('reject-booking/<int:bid>/', views.RejectBooking, name='RejectBooking'),
    path('GarageHome/', views.GarageHome,name='GarageHome'),
        # Main update work page (also handles spare part requests)
    path('UpdateWork/<int:id>/', views.UpdateWork, name='UpdateWork'),

    # AJAX call to fetch spare parts dynamically
    path('ajax/get-spareparts/', views.get_spareparts, name='get_spareparts'),


   

    # # Optional: Buy spare part after approval
    # path('buy-spare/<int:request_id>/', views.BuySpare, name='BuySpare'),

    path('sparepart/<int:part_id>/<int:booking_id>/', views.SparePartDetail, name='SparePartDetail'),

    path('sparepart/filter/', views.SparePartFilter, name='SparePartFilter'),

    path("DeleteSpareRequest/<int:rid>/",views.DeleteSpareRequest, name="DeleteSpareRequest"),


    path("SpareCheckout/<int:rid>/", views.SpareCheckout, name="SpareCheckout"),
    path("SparePayment/<int:rid>/", views.SparePayment, name="SparePayment"),

   
# Workshop/urls.py
    path('spare-installed/<int:rid>/',views.MarkSpareInstalled,name='MarkSpareInstalled'),

    path( 'workdone/<int:bid>/',views.Workdone,name='Workdone'),

    path('confirm-bill/<int:bid>/', views.ConfirmBill, name='ConfirmBill'),

    path('mark-delivered/<int:bid>/', views.MarkDelivered, name='MarkDelivered'),

    path("ServiceHistory/", views.ServiceHistory, name="ServiceHistory"),

    path("WorkshopComplaintList/",views.WorkshopComplaintList,name="WorkshopComplaintList"),

    path("WorkshopComplaintReply/<int:wcid>/",views.WorkshopComplaintReply,name="WorkshopComplaintReply"),

    path("mark-installed/<int:rid>/",views.MarkInstalled,name="MarkInstalled"),

    path("not-suitable/<int:id>/",views.MarkNotSuitable,name="MarkNotSuitable"),

    path("SparepartRequestList/",views.SparepartRequestList,name="SparepartRequestList"),

   path("rate-sparepart/<int:rid>/",views.RateSparePart,name="RateSparePart"),

  path("rate-store/<int:rid>/",views.RateSpareStore,name="RateSpareStore"),

   path("website-complaint/", views.website_complaint, name="website_complaint"),

    path('logout/', views.WorkshopLogout, name='WorkshopLogout'),

   path('poster/manage/', views.poster_manage, name='poster_manage'),
    path('poster/delete/<int:pid>/', views.poster_delete, name='poster_delete'),

    # Workshop/urls.py
    path('get-new-bookings-count/', views.get_new_bookings_count, name='get_new_bookings_count'),

   path('Documentation/', views.Documentation, name='Documentation'),
   path('DeleteWorkshop/', views.DeleteWorkshop, name='DeleteWorkshop'),



        

   


]