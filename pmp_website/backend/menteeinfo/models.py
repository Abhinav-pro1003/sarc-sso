from django.db import models
from .options import *
	
# #mentor data
# class Mentor(models.Model):
# 	id = models.AutoField(primary_key=True)
# 	rollno=models.CharField(max_length=9, null=True)
# 	department=models.CharField( max_length=255, null=True)
# 	degree=models.CharField( max_length=255, null=True)
# 	graduation_year=models.CharField( max_length=10, null=True)
# 	workprofile=models.CharField( max_length=255, null=True)
# 	company=models.CharField( max_length=255, null=True)
# 	experience=models.CharField(max_length=350, null=True)
# 	field = models.CharField(max_length=10, null=True)
# 	specialization = models.CharField(max_length= 100, null=True)
# 	# hits = models.IntegerField(default = 0, null=True)
# 	# gray_out = models.CharField(max_length = 1000, default = 1, null=True)

# #temp to check preferences
# class temp(models.Model):
# 	preference_1 = models.CharField(max_length = 10)
# 	preference_2 = models.CharField(max_length = 10)
# 	preference_3 = models.CharField(max_length = 10)
# 	preference_4 = models.CharField(max_length = 10)
# 	preference_5 = models.CharField(max_length = 10)

class Registration(models.Model):

    id=models.AutoField(primary_key=True)
    fullname=models.CharField( max_length=255)
    rollno=models.CharField(max_length=9)
    department=models.CharField( max_length=255, choices=BRANCH_CHOICES)
    department_other=models.CharField(max_length=255, blank=True, null=True)
    degree=models.CharField( max_length=255, choices=DEGREE_CHOICES)
    degree_other=models.CharField( max_length=255, blank=True, null=True)
    # graduation_year=models.CharField( max_length=10)
    graduation_year = models.IntegerField()
    experience=models.TextField()
    contact=models.CharField( max_length=12)
    email=models.CharField(max_length=255)
    
    placementOrGrad = models.CharField(max_length=255, choices=OPTIONS)
    
    
    designation=models.CharField(max_length=255, blank=True)
    company_name=models.CharField(max_length=255, blank=True)
    experience=models.TextField()
    
    
    field_pref1 = models.CharField(max_length=255, choices=PLACEMENT_FIELDS, null=True)
    field_pref2 = models.CharField(max_length=255, choices=PLACEMENT_FIELDS, null=True)
    field_pref3 = models.CharField(max_length=255, choices=PLACEMENT_FIELDS, null=True)
    

    
    university_name=models.CharField(max_length=255, blank=True, null=True)

    
    branch = models.CharField(max_length=255, choices=BRANCH_CHOICES, null=True)
    branch_subdivision = models.CharField(max_length=255, blank=True, null=True)

    preferred_mentees = models.CharField(max_length=100, null=True, blank=True)
    
    suggestions=models.TextField(blank=True, null=True)
    
    alumni_recommendations = models.TextField(blank=True, null=True)
    
    populariy1 = models.IntegerField(default=0)
    populariy2 = models.IntegerField(default=0)
    populariy3 = models.IntegerField(default=0)
    populariy4 = models.IntegerField(default=0)
    populariy5 = models.IntegerField(default=0)
    
    shouldShow = models.BooleanField(default=True)
    
    def __str__(self):
        return self.fullname+"_"+self.field_pref1




class Mentee(models.Model):
    id = models.AutoField(primary_key = True)
    full_name = models.CharField(max_length =255, null=True)
    roll_no = models.CharField(max_length = 9, null=True)
    department = models.CharField(max_length = 255, null=True)
    degree = models.CharField(max_length=255, null=True)
    contact_number = models.CharField(max_length = 12, null=True)
    email_id = models.CharField(max_length = 255, null=True)
    placementOrGrad = models.CharField(max_length=255, choices=OPTIONS)
    preference_1 = models.CharField(max_length = 10, null=True)
    preference_2 = models.CharField(max_length = 10, null=True)
    preference_3 = models.CharField(max_length = 10, null=True)
    preference_4 = models.CharField(max_length = 10, null=True)
    preference_5 = models.CharField(max_length = 10, null=True)
    sop = models.TextField(null=True)
    suggestion = models.TextField(null=True)
    
    def __str__(self):
        return self.full_name+"_"+self.department


class PMPProfile(models.Model):
    username = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    hostel_number = models.CharField(max_length=10, blank=True)
    department_name = models.CharField(max_length=80, blank=True)
    graduation_year_expected = models.PositiveIntegerField(null=True, blank=True)
    mentorship_goal = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class SavedMentor(models.Model):
    user = models.ForeignKey(PMPProfile, related_name="saved_mentors", on_delete=models.CASCADE)
    mentor_name = models.CharField(max_length=100)
    mentor_domain = models.CharField(max_length=100)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class MentorshipSession(models.Model):
    user = models.ForeignKey(PMPProfile, related_name="sessions", on_delete=models.CASCADE)
    mentor_name = models.CharField(max_length=100)
    session_topic = models.CharField(max_length=255)
    session_date = models.DateField()
    status = models.CharField(max_length=30, default="requested")
    created_at = models.DateTimeField(auto_now_add=True)


class WishlistItem(models.Model):
    user = models.ForeignKey(PMPProfile, related_name="wishlist_items", on_delete=models.CASCADE)
    company = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    priority = models.PositiveSmallIntegerField(default=3)
    created_at = models.DateTimeField(auto_now_add=True)


class ResumeSubmission(models.Model):
    ROLE_CHOICES = (
        ("student", "Student"),
        ("reviewer", "Reviewer"),
        ("admin", "Admin"),
    )

    roll_number = models.CharField(max_length=20)
    student_name = models.CharField(max_length=100)
    uploaded_by_role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")
    created_at = models.DateTimeField(auto_now_add=True)


class ResumeVersion(models.Model):
    submission = models.ForeignKey(ResumeSubmission, related_name="versions", on_delete=models.CASCADE)
    version_number = models.PositiveIntegerField()
    resume_url = models.URLField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("submission", "version_number")


class ReviewAssignment(models.Model):
    submission = models.ForeignKey(ResumeSubmission, related_name="assignments", on_delete=models.CASCADE)
    reviewer_roll_number = models.CharField(max_length=20)
    reviewer_name = models.CharField(max_length=100)
    assigned_at = models.DateTimeField(auto_now_add=True)


class ResumeFeedback(models.Model):
    assignment = models.ForeignKey(ReviewAssignment, related_name="feedback_entries", on_delete=models.CASCADE)
    version = models.ForeignKey(ResumeVersion, related_name="feedback_entries", on_delete=models.CASCADE)
    feedback_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
