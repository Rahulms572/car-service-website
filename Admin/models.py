from django.db import models

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=50)


class tbl_place(models.Model):
    place_name=models.CharField(max_length=50)
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)

class tbl_admin(models.Model):
    admin_name = models.CharField(max_length=100)
    admin_email = models.EmailField()
    admin_photo = models.FileField(
        upload_to='Assets/File/adminDocs',
        blank=True,
        null=True
    )
    admin_password = models.CharField(max_length=100)

class tbl_vehiclebrand(models.Model):
    vehiclebrand_name=models.CharField(max_length=30)

class tbl_vehicletype(models.Model):
    vehicletype_name=models.CharField(max_length=30)
    vehiclebrand=models.ForeignKey(tbl_vehiclebrand,on_delete=models.CASCADE)

class tbl_vehiclemodel(models.Model):
     vehiclemodel_name=models.CharField(max_length=30)
     vehiclemodel_enginetype=models.CharField(max_length=30) 
    
    
     vehiclemodel_transmission=models.CharField(max_length=30)
    
     
     
     vehiclemodel_carphoto=models.FileField(upload_to='Assets/File/vehicleDocs',blank=True,null=True)
     vehicletype=models.ForeignKey(tbl_vehicletype,on_delete=models.CASCADE)
    




class tbl_servicetype(models.Model):
    servicetype_name=models.CharField(max_length=40)

class tbl_servicecategory(models.Model):
    servicecategory_name = models.CharField(max_length=40)
    servicecategory_dis = models.TextField(blank=True, null=True)
    servicetype = models.ForeignKey(tbl_servicetype, on_delete=models.CASCADE)

 

class tbl_spcategory(models.Model):
    vehiclemodel = models.ForeignKey(tbl_vehiclemodel, on_delete=models.CASCADE)
    spcategory_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.spcategory_name} - {self.vehiclemodel}"


class tbl_spsubcategory(models.Model):
    spcategory = models.ForeignKey(tbl_spcategory, on_delete=models.CASCADE)
    spsubcategory_name = models.CharField(max_length=50)

    def __str__(self):
        return self.spsubcategory_name
    

class tbl_spbrand(models.Model):
    brand_name = models.CharField(max_length=100, unique=True)
    brand_description = models.TextField(blank=True)
    brand_logo = models.ImageField(upload_to="brand_logo/", blank=True)

    def __str__(self):
        return self.brand_name




