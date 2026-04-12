from django.urls import path,include
from django.shortcuts import render,redirect
from Spareparts import views
app_name='Spareparts'
urlpatterns = [
    path('Dashboard/',views.Dashboard,name='Dashboard'),
    path('Myprofile/',views.Myprofile,name='Myprofile'),
    path('Editprofile',views.Editprofile,name='Editprofile'),
    path('Changepassword',views.Changepassword,name='Changepassword'),
     path('add/', views.SparePartAdd, name='SparePartAdd'),
    path('edit/<int:eid>/', views.SparePartAdd, name='EditSparePart'),
    path('delete/<int:id>/', views.DelSparePart, name='DelSparePart'),
    path('add-stock/<int:id>/', views.AddStock, name='AddStock'),

     path("ViewBookings/", views.ViewBookings, name="ViewBookings"),
    path("UpdateSpareStatus/<int:rid>/<int:status>/",views.UpdateSpareStatus,name="UpdateSpareStatus"),
    


   path("SparepartStoreComplaint/",views.SparepartStoreComplaint,name="SparepartStoreComplaint"),

    path('SparepartsLogout/', views.SparepartsLogout, name='SparepartsLogout'),
    path('get-new-orders-count/', views.get_new_orders_count, name='get_new_orders_count'),
    path('Documentation/', views.Documentation, name='Documentation'),
    path('DeleteStore/', views.DeleteStore, name='DeleteStore'),
    path('get-categories/', views.get_categories, name='get_categories'),
    path('get-subcategories/', views.get_subcategories, name='get_subcategories'),
















]