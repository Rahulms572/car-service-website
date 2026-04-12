from django.urls import path,include
from Guest import views
app_name='Guest'
urlpatterns = [
   path('OwnerSignUp/',views.OwnerSignUp,name='OwnerSignUp'),
   path('AjaxPlace/',views.AjaxPlace,name='AjaxPlace'),
   path('WorkshopSignUp/',views.WorkshopSignUp,name='WorkshopSignUp'),
   path('SparepartSignUp/',views.SparepartSignUp,name='SparepartSignUp'),
   path('Login/',views.Login,name='Login'),
   path('',views.Index,name='Index'),
   path('check-email-availability/', views.check_email_availability, name='CheckEmailAvailability'),
   path('check-workshop-email/', views.check_workshop_email, name='CheckWorkshopEmail'),
   path('Service/',views.Service,name='Service'),
   path('About/',views.About,name='About'),
   path('ForgotPassword/', views.ForgotPassword, name="ForgotPassword"),
   path('VerifyOTP/', views.VerifyOTP, name="VerifyOTP"),

   
   
]