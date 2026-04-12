
from django.db import models
from Admin.models import *

class tbl_owner(models.Model):
    owner_name = models.CharField(max_length=100)
    owner_email = models.EmailField()
    owner_contact = models.CharField(max_length=15)
    owner_address = models.TextField()

    owner_dob = models.DateField(null=True, blank=True)
    
    place = models.ForeignKey(tbl_place, on_delete=models.CASCADE)

    pincode=models.CharField(max_length=10)

    owner_photo = models.FileField(upload_to='Assets/File/OwnerDocs',blank=True,null=True)
    owner_password = models.CharField(max_length=100)

 
    
class tbl_workshop(models.Model):
    workshop_name=models.CharField(max_length=100)
    workshop_email=models.EmailField()
    workshop_contact=models.CharField(max_length=15)
    workshop_address=models.TextField()        
    workshop_since=models.DateField(null=True, blank=True)        
    place=models.ForeignKey(tbl_place, on_delete=models.CASCADE)
    pincode=models.CharField(max_length=10)
    workshop_proof=models.FileField(upload_to='Assets/File/WorkshopDocs',blank=True,null=True)
    service_providedcars=models.FileField(upload_to='Assets/File/WorkshopDocs',blank=True,null=True)
    workshop_logo=models.FileField(upload_to='Assets/File/WorkshopDocs',blank=True,null=True)     
    workshop_photo=models.FileField(upload_to='Assets/File/WorkshopDocs',blank=True,null=True)   
    workshop_status=models.IntegerField(default=0)     
    workshop_password=models.CharField(max_length=100)
                
class tbl_sparepartstore(models.Model):
    sparepartstore_name=models.CharField(max_length=100)
    sparepartstore_email=models.EmailField()
    sparepartstore_contact=models.CharField(max_length=15)
    sparepartstore_address=models.TextField()        
    sparepartstore_since=models.DateField(null=True, blank=True)        
    place=models.ForeignKey(tbl_place, on_delete=models.CASCADE)
    pincode=models.CharField(max_length=10)
    sparepartstore_proof=models.FileField(upload_to='Assets/File/sparepartstoreDocs',blank=True,null=True)
    sparepartstore_logo=models.FileField(upload_to='Assets/File/sparepartstoreDocs',blank=True,null=True)      
    sparepartstore_password=models.CharField(max_length=100)
    sparepartstore_status=models.IntegerField(default=0)







              
            
