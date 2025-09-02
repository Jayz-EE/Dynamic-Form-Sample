from django.db import models
from academic_term.models import AcademicTerm
from students.models import Student

class ChoiceForeignKey(models.ForeignKey):
    def __init__(self, *args, **kwargs):
        # Boolean to indicate this is a choice field
        self.is_choice_field = kwargs.pop('is_choice_field', False)
        
        # Type of choice UI (select, radio, checklist, etc.)
        self.choices_type = kwargs.pop('choices_type', 'select')  # default to 'select'
        
        super().__init__(*args, **kwargs)

class ChoiceCharField(models.CharField):
    def __init__(self, *args, **kwargs):
        self.is_choice_field = kwargs.pop('is_choice_field', False)
        self.choices_type = kwargs.pop('choices_type', 'select')
        super().__init__(*args, **kwargs)

specialization_choices = [
    ('Computer Science', 'Computer Science'),
    ('Mathematics', 'Mathematics'),
    ('Physics', 'Physics'),
    ('Chemistry', 'Chemistry'),
    ('Biology', 'Biology'),
    ('Engineering', 'Engineering'),
    ('Business', 'Business'),
    ('Economics', 'Economics'),
    ('Psychology', 'Psychology'),
    ('Sociology', 'Sociology'),
    ('History', 'History'),
    ('Literature', 'Literature'),
    ('Philosophy', 'Philosophy'),
    ('Art', 'Art'),
    ('Music', 'Music'),
    ('Education', 'Education'),
    ('Law', 'Law'),
    ('Medicine', 'Medicine'),
    ('Nursing', 'Nursing'),
    ('Public Health', 'Public Health'),
    ('Social Work', 'Social Work')
]

# Create your models here.
class Course(models.Model):
    academic_term = ChoiceForeignKey('academic_term.AcademicTerm', on_delete=models.PROTECT, is_choice_field=True, choices_type='select')
    specialization = ChoiceCharField(max_length=100, is_choice_field=True, blank=True, null=True, choices_type='checklist', choices=specialization_choices)
    course_code = models.CharField(max_length=10)
    course_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)