from django.db import models
from django.contrib.auth.models import User

# Part C: Secure Model
class StudentRecord(models.Model):
    """
    Stores student academic information.
    owner links each record to a Django User (for student self-access).
    """
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='records')
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    year_level = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} — {self.course} Year {self.year_level}"
