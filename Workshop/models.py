from django.db import models
from Admin.models import *
from Owner.models import *
from Workshop.models import tbl_workshop



class tbl_workshop_complaint(models.Model):
    booking = models.ForeignKey(
        tbl_servicebooking, on_delete=models.CASCADE,
        null=True, blank=True
    )
    workshop = models.ForeignKey(
        tbl_workshop, on_delete=models.CASCADE
    )
    owner = models.ForeignKey(
        tbl_owner, on_delete=models.CASCADE,
        null=True, blank=True
    )
    complaint_text = models.TextField()
    reply_text = models.TextField(blank=True, null=True)
    status = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


class tbl_myservices(models.Model):
    servicecategory = models.ForeignKey(
        tbl_servicecategory,
        on_delete=models.CASCADE
    )
    workshop = models.ForeignKey(
        tbl_workshop,
        on_delete=models.CASCADE
    )
    vehiclemodel = models.ForeignKey(
        tbl_vehiclemodel,
        on_delete=models.CASCADE
    )
    service_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


# Workshop/models.py

class tbl_workshop_rating(models.Model):
    servicebooking = models.OneToOneField(
        tbl_servicebooking,
        on_delete=models.CASCADE,
        null=True,      # ✅ TEMP
        blank=True     # ✅ TEMP
    )
    workshop = models.ForeignKey(tbl_workshop, on_delete=models.CASCADE)
    owner = models.ForeignKey(tbl_owner, on_delete=models.CASCADE)
    rating = models.IntegerField()
    review = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)



class tbl_workshop_poster(models.Model):
    workshop = models.ForeignKey(
        tbl_workshop,
        on_delete=models.CASCADE,
        related_name="posters"
    )

   
    title = models.CharField(max_length=255)

    background_image = models.ImageField(
        upload_to='Assets/file/WorkshopDocs/WorkshopPoster/bg'
    )
    side_image = models.ImageField(
        upload_to='Assets/file/WorkshopDocs/WorkshopPoster/Side/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # ❌ NO Meta ordering here
