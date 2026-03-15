
from django.db import models
from accounts.models import User

class Availability(models.Model):
    doctor = models.ForeignKey(User,on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_booked = models.BooleanField(default=False)

class Booking(models.Model):
    patient = models.ForeignKey(User,on_delete=models.CASCADE)
    slot = models.OneToOneField(Availability,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
