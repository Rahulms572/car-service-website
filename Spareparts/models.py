from django.db import models
from Owner.models import *
from Admin.models import *


class tbl_sparepart(models.Model):
    vehiclemodel = models.ForeignKey(tbl_vehiclemodel, on_delete=models.CASCADE)
    spcategory = models.ForeignKey(tbl_spcategory, on_delete=models.CASCADE)
    spsubcategory = models.ForeignKey(tbl_spsubcategory, on_delete=models.CASCADE)
    brand = models.ForeignKey(tbl_spbrand, on_delete=models.CASCADE)
    sparepartstore = models.ForeignKey(tbl_sparepartstore, on_delete=models.CASCADE, null=True, blank=True)  

    part_name = models.CharField(max_length=100)
    part_number = models.CharField(max_length=50, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="Assets/File/sparepartsphoto", blank=True)

    def __str__(self):
        return f"{self.part_name} - {self.brand.brand_name}"
    

    
class tbl_sparepart_request(models.Model):

    STATUS_PENDING = 0
    STATUS_APPROVED = 1
    STATUS_REJECTED = 2
    STATUS_ORDERED = 3
    STATUS_PACKED = 4
    STATUS_SHIPED = 5
    STATUS_OUTFORDELIVERY = 6
    STATUS_ORDERDELIVERED = 7
    STATUS_NOT_SUITABLE = 8
    STATUS_RETURNED = 9
    STATUS_INSTALLED = 10

    STATUS_CHOICES = (
        (STATUS_PENDING, "Pending"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_REJECTED, "Rejected"),
        (STATUS_ORDERED, "Ordered"),
        (STATUS_PACKED, "Packed"),
        (STATUS_SHIPED, "Shipped"),
        (STATUS_OUTFORDELIVERY, "Out for delivery"),
        (STATUS_ORDERDELIVERED, "Order delivered"),
        (STATUS_NOT_SUITABLE, "Not Suitable"),
        (STATUS_RETURNED, "Returned"),
        (STATUS_INSTALLED, "Installed"),
    )

    servicebooking = models.ForeignKey(tbl_servicebooking, on_delete=models.CASCADE)
    owner = models.ForeignKey(tbl_owner, on_delete=models.CASCADE)
    workshop = models.ForeignKey(tbl_workshop, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(tbl_ownervehicle, on_delete=models.CASCADE)

    # ✅ TEMP: allow null for old rows
    sparepartstore = models.ForeignKey(
        tbl_sparepartstore,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    sparepart = models.ForeignKey(tbl_sparepart, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    request_date = models.DateTimeField(auto_now_add=True)

    status = models.IntegerField(default=STATUS_PENDING, choices=STATUS_CHOICES)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.sparepart.part_name} - {self.owner}"

    

class tbl_sparepart_rating(models.Model):
    sparepart_request = models.ForeignKey(
        tbl_sparepart_request,
        on_delete=models.CASCADE,
        null=True,      # ✅ TEMP
        blank=True      # ✅ TEMP
    )
    workshop = models.ForeignKey(tbl_workshop, on_delete=models.CASCADE)
    rating = models.IntegerField()
    review = models.TextField(blank=True)


class tbl_store_rating(models.Model):
    sparepart_request = models.ForeignKey(
        tbl_sparepart_request,
        on_delete=models.CASCADE,
        null=True,      # ✅ TEMP
        blank=True     # ✅ TEMP
    )
    workshop = models.ForeignKey(tbl_workshop, on_delete=models.CASCADE)
    rating = models.IntegerField()
    review = models.TextField(blank=True)




class tbl_sparepartstore_complaint(models.Model):
    sparepartstore = models.ForeignKey(
        tbl_sparepartstore, on_delete=models.CASCADE
    )
    complaint_title = models.CharField(max_length=200)
    complaint_content = models.TextField()
    reply = models.TextField(blank=True, null=True)
    complaint_date = models.DateField(auto_now_add=True)
    complaint_status = models.IntegerField(default=0)  # 0 = pending, 1 = replied