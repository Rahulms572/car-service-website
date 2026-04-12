from django.urls import path,include
from . import views

app_name='Admin'
urlpatterns = [
   path('District/',views.District,name='District'),
   path('delDistrict/<int:did>',views.delDistrict,name='delDistrict'),
   path('editDistrict/<int:eid>',views.editDistrict,name='editDistrict'),

   path('SpareCategoryAdd/',views.SpareCategoryAdd,name='SpareCategoryAdd'),
   path('delSpcategory/<int:didsp>',views.delSpcategory,name='delSpcategory'),
   path('editSpcategory/<int:eidsp>',views.editSpcategory,name='editSpcategory'),
   path('SpSubCategoryAdd/',views.SpSubCategoryAdd,name='SpSubCategoryAdd'),
   path('delSpSubcategory/<int:didsps>',views.delSpSubcategory,name='delSpSubcategory'),
   path('editSpSubcategory/<int:eidsps>',views.editSpSubcategory,name='editSpSubcategory'),

   path('Place/',views.Place,name='Place'),
   path('delPlace/<int:didp>',views.delPlace,name='delPlace'),
   path('editPlace/<int:eidp>',views.editPlace,name='editPlace'),
   path('AdminSignUp',views.AdminSignUp,name='AdminSignUp'), 
   path('AdminDashboard',views.AdminDashboard,name='AdminDashboard'),
   path('MyProfile',views.MyProfile,name='MyProfile'),
   path('ChangePassword',views.ChangePassword,name='ChangePassword'),
   path('EditProfile',views.EditProfile,name='EditProfile'),
   path('Viewworkshop',views.Viewworkshop,name='Viewworkshop'),
   path('ViewsAcceptworkshop/<int:acid>',views.ViewsAcceptworkshop,name='ViewsAcceptworkshop'),
   path('ViewsRejectworkshop/<int:rid>',views.ViewsRejectworkshop,name='ViewsRejectworkshop'),

   path('Viewsparepart',views.Viewssparepart,name='Viewssparepart'),
   path('ViewsAcceptSparepart/<int:acid>',views.ViewsAcceptSparepart,name='ViewsAcceptSparepart'),
   path('ViewsRejectSparepart/<int:rid>',views.ViewsRejectSparepart,name='ViewsRejectSparepart'),
   path('ViewOwnerlist/',views.ViewOwnerlist,name='ViewOwnerlist'),

   path('Vehiclebrand/', views.Vehiclebrand, name="Vehiclebrand"),
   path('deleteVehiclebrand/<int:bid>/', views.deleteVehiclebrand, name="deleteVehiclebrand"),
   path('editVehiclebrand/<int:bid>/', views.editVehiclebrand, name="editVehiclebrand"),


   path('Vehicletype/', views.Vehicletype, name="Vehicletype"),
   path('deleteVehicletype/<int:tid>/', views.deleteVehicletype, name="deleteVehicletype"),
   path('editVehicletype/<int:tid>/', views.editVehicletype, name="editVehicletype"),


   path('Vehiclemodel/', views.Vehiclemodel, name="Vehiclemodel"),
   path('deletevehiclemodel/<int:vid>/', views.deletevehiclemodel, name="deletevehiclemodel"),
   path('editvehiclemodel/<int:vid>/', views.editvehiclemodel, name="editvehiclemodel"),
   path('ajaxtype/', views.ajaxtype, name="ajaxtype"),


   path('ServiceType',views.ServiceType,name='ServiceType'),
   path('delServiceType/<int:did>',views.delServiceType,name='delServiceType'),
   path('editServiceType/<int:eid>',views.editServiceType,name='editServiceType'),

    path('ServiceCategory',views.ServiceCategory,name='ServiceCategory'),
   path('delServiceCategory/<int:didp>',views.delServiceCategory,name='delServiceCategory'),
   path('editServiceCategory/<int:eidp>',views.editServiceCategory,name='editServiceCategory'),

   path('SpareCategoryAdd',views.SpareCategoryAdd,name='SpareCategoryAdd'),

   path('SpBrandAdd/', views.SpBrandAdd, name='SpBrandAdd'),
   path('delspbrand/<int:id>/', views.DelSpBrand, name='DelSpBrand'),
   
   path("admin_view_complaints/", views.admin_view_complaints, name="admin_view_complaints"),

   path('AdminLogout/', views.AdminLogout, name='AdminLogout'),
   
   path('Documentation/', views.Documentation, name='Documentation'),

   path('get_admin_context/', views.get_admin_context, name='get_admin_context'),
   path('DeleteAdmin/', views.DeleteAdmin, name='DeleteAdmin'),


 

]

   




   
   


  
