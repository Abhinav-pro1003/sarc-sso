import csv
import django
import os


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "pmep.settings")  # change if your settings file has a different name
django.setup()

from menteeinfo.models import Registration
from django.conf import settings
settings.DATABASES['default']['NAME'] = '/BeastPMP/db.sqlite3'
with open('registration_finally1000.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow([
        'fullname', 'rollno', 'department', 'department_other',
        'degree', 'degree_other', 'graduation_year', 'contact', 'email',
        'placementOrGrad', 'designation', 'company_name', 'experience',
        'field_pref1', 'field_pref2', 'field_pref3',
        'university_name', 'branch', 'branch_subdivision',
        'preferred_mentees', 'suggestions', 'alumni_recommendations',
        'populariy1', 'populariy2', 'populariy3', 'populariy4', 'populariy5',
        'shouldShow'
    ])
    for r in Registration.objects.all():
        writer.writerow([
            r.fullname, r.rollno, r.department, r.department_other,
            r.degree, r.degree_other, r.graduation_year, r.contact, r.email,
            r.placementOrGrad, r.designation, r.company_name, r.experience,
            r.field_pref1, r.field_pref2, r.field_pref3,
            r.university_name, r.branch, r.branch_subdivision,
            r.preferred_mentees, r.suggestions, r.alumni_recommendations,
            r.populariy1, r.populariy2, r.populariy3, r.populariy4, r.populariy5,
            r.shouldShow
        ])
from django.db import connection
print("DB path being used:", connection.settings_dict['NAME'])