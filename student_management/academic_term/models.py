from django.db import models
from django.db.models import UniqueConstraint

# Create your models here.
class AcademicTerm(models.Model):
    school_year = models.CharField(max_length=9)
    semester = models.CharField(max_length=100)

    class Meta:
        constraints = [
            UniqueConstraint(fields=['school_year', 'semester'], name='unique_academic_term')
        ]

    def __str__(self):
    
        return f"{self.school_year} - {self.semester}"
    
