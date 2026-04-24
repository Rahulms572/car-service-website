from django.db import models
from Admin.models import *
from Guest.models import *


class tbl_ownervehicle(models.Model):
    owner = models.ForeignKey(tbl_owner, on_delete=models.CASCADE)
    vehiclemodel = models.ForeignKey(tbl_vehiclemodel, on_delete=models.CASCADE)
    engine_no = models.CharField(max_length=100)
    chassis_no = models.CharField(max_length=100)
    registration_no = models.CharField(max_length=100)

    def __str__(self):
        return self.registration_no

@property
def has_active_booking(self):
    from Workshop.models import tbl_servicebooking

    return tbl_servicebooking.objects.filter(
        vehicle=self,
        booking_status__in=[
            tbl_servicebooking.STATUS_BOOKED,         # 0
            tbl_servicebooking.STATUS_ACCEPTED,       # 1
            tbl_servicebooking.STATUS_BILL_GENERATED, # 3
            tbl_servicebooking.STATUS_PAID,           # 4
        ]
    ).exists()

    


from django.db import models

class tbl_servicebooking(models.Model): 
    owner = models.ForeignKey(tbl_owner, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(tbl_ownervehicle, on_delete=models.CASCADE)
    workshop = models.ForeignKey(tbl_workshop, on_delete=models.CASCADE)

    servicebooking_amount = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    spareparts_amount = models.DecimalField(
        max_digits=10, decimal_places=2, default=0
    )

    extrawork_amount = models.DecimalField(
        max_digits=10, decimal_places=2, default=0
    )

    total_amount = models.DecimalField(
        max_digits=10, decimal_places=2, default=0
    )


    payment_mode = models.CharField(
        max_length=20,
        choices=(
            ("COD", "Cash on Delivery"),
            ("ONLINE", "Online Payment"),
        ),
        blank=True,
        null=True
    )

    booking_date = models.DateTimeField(auto_now_add=True)
    
      # ✅ STATUS DEFINITIONS
    STATUS_BOOKED = 0
    STATUS_ACCEPTED = 1
    STATUS_REJECTED = 2
    STATUS_BILL_GENERATED = 3
    STATUS_PAID = 4
    STATUS_COMPLETED = 5   # ✅ SERVICE COMPLETED

    booking_status = models.IntegerField(default=STATUS_BOOKED)

    subcategory = models.ForeignKey(tbl_servicecategory, on_delete=models.CASCADE)

    # ✅ ADD THIS EXACT CODE
    @property
    def can_work_done(self):
        spares = self.tbl_sparepart_request_set.all()

        # 1️⃣ No spare parts requested
        if not spares.exists():
            return True

        # 2️⃣ Block if any spare is still in progress 
        in_progress_statuses = [
            0,  # PENDING
            1,  # APPROVED
            3,  # ORDERED
            4,  # PACKED
            5,  # SHIPED
            6,  # OUT FOR DELIVERY
        ]

        if spares.filter(status__in=in_progress_statuses).exists():
            return False

        # 3️⃣ All remaining are REJECTED or INSTALLED
        return True





class tbl_owner_website_complaint(models.Model):
    owner = models.ForeignKey(tbl_owner, on_delete=models.CASCADE)
    complaint_text = models.TextField()
    reply_text = models.TextField(blank=True, null=True)
    status = models.IntegerField(default=0)  # 0 = Pending, 1 = Replied
    rating = models.IntegerField(default=5)  # 1-5 stars
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Owner Complaint #{self.id}"