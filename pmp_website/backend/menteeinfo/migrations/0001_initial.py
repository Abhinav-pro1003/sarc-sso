from django.db import migrations, models
import django.db.models.deletion
import menteeinfo.options


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Mentee",
            fields=[
                ("id", models.AutoField(primary_key=True, serialize=False)),
                ("full_name", models.CharField(max_length=255, null=True)),
                ("roll_no", models.CharField(max_length=9, null=True)),
                ("department", models.CharField(max_length=255, null=True)),
                ("degree", models.CharField(max_length=255, null=True)),
                ("contact_number", models.CharField(max_length=12, null=True)),
                ("email_id", models.CharField(max_length=255, null=True)),
                ("placementOrGrad", models.CharField(choices=menteeinfo.options.OPTIONS, max_length=255)),
                ("preference_1", models.CharField(max_length=10, null=True)),
                ("preference_2", models.CharField(max_length=10, null=True)),
                ("preference_3", models.CharField(max_length=10, null=True)),
                ("preference_4", models.CharField(max_length=10, null=True)),
                ("preference_5", models.CharField(max_length=10, null=True)),
                ("sop", models.TextField(null=True)),
                ("suggestion", models.TextField(null=True)),
            ],
        ),
        migrations.CreateModel(
            name="PMPProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("username", models.CharField(max_length=50)),
                ("name", models.CharField(max_length=100)),
                ("roll_number", models.CharField(max_length=20, unique=True)),
                ("hostel_number", models.CharField(blank=True, max_length=10)),
                ("department_name", models.CharField(blank=True, max_length=80)),
                ("graduation_year_expected", models.PositiveIntegerField(blank=True, null=True)),
                ("mentorship_goal", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name="Registration",
            fields=[
                ("id", models.AutoField(primary_key=True, serialize=False)),
                ("fullname", models.CharField(max_length=255)),
                ("rollno", models.CharField(max_length=9)),
                ("department", models.CharField(choices=menteeinfo.options.BRANCH_CHOICES, max_length=255)),
                ("department_other", models.CharField(blank=True, max_length=255, null=True)),
                ("degree", models.CharField(choices=menteeinfo.options.DEGREE_CHOICES, max_length=255)),
                ("degree_other", models.CharField(blank=True, max_length=255, null=True)),
                ("graduation_year", models.IntegerField()),
                ("experience", models.TextField()),
                ("contact", models.CharField(max_length=12)),
                ("email", models.CharField(max_length=255)),
                ("placementOrGrad", models.CharField(choices=menteeinfo.options.OPTIONS, max_length=255)),
                ("designation", models.CharField(blank=True, max_length=255)),
                ("company_name", models.CharField(blank=True, max_length=255)),
                ("field_pref1", models.CharField(choices=menteeinfo.options.PLACEMENT_FIELDS, max_length=255, null=True)),
                ("field_pref2", models.CharField(choices=menteeinfo.options.PLACEMENT_FIELDS, max_length=255, null=True)),
                ("field_pref3", models.CharField(choices=menteeinfo.options.PLACEMENT_FIELDS, max_length=255, null=True)),
                ("university_name", models.CharField(blank=True, max_length=255, null=True)),
                ("branch", models.CharField(choices=menteeinfo.options.BRANCH_CHOICES, max_length=255, null=True)),
                ("branch_subdivision", models.CharField(blank=True, max_length=255, null=True)),
                ("preferred_mentees", models.CharField(blank=True, max_length=100, null=True)),
                ("suggestions", models.TextField(blank=True, null=True)),
                ("alumni_recommendations", models.TextField(blank=True, null=True)),
                ("populariy1", models.IntegerField(default=0)),
                ("populariy2", models.IntegerField(default=0)),
                ("populariy3", models.IntegerField(default=0)),
                ("populariy4", models.IntegerField(default=0)),
                ("populariy5", models.IntegerField(default=0)),
                ("shouldShow", models.BooleanField(default=True)),
            ],
        ),
        migrations.CreateModel(
            name="ResumeSubmission",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("roll_number", models.CharField(max_length=20)),
                ("student_name", models.CharField(max_length=100)),
                (
                    "uploaded_by_role",
                    models.CharField(
                        choices=[("student", "Student"), ("reviewer", "Reviewer"), ("admin", "Admin")],
                        default="student",
                        max_length=20,
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name="SavedMentor",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("mentor_name", models.CharField(max_length=100)),
                ("mentor_domain", models.CharField(max_length=100)),
                ("notes", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "user",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="saved_mentors", to="menteeinfo.pmpprofile"),
                ),
            ],
        ),
        migrations.CreateModel(
            name="ReviewAssignment",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("reviewer_roll_number", models.CharField(max_length=20)),
                ("reviewer_name", models.CharField(max_length=100)),
                ("assigned_at", models.DateTimeField(auto_now_add=True)),
                (
                    "submission",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="assignments", to="menteeinfo.resumesubmission"),
                ),
            ],
        ),
        migrations.CreateModel(
            name="ResumeVersion",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("version_number", models.PositiveIntegerField()),
                ("resume_url", models.URLField()),
                ("uploaded_at", models.DateTimeField(auto_now_add=True)),
                (
                    "submission",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="versions", to="menteeinfo.resumesubmission"),
                ),
            ],
            options={"unique_together": {("submission", "version_number")}},
        ),
        migrations.CreateModel(
            name="MentorshipSession",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("mentor_name", models.CharField(max_length=100)),
                ("session_topic", models.CharField(max_length=255)),
                ("session_date", models.DateField()),
                ("status", models.CharField(default="requested", max_length=30)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "user",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="sessions", to="menteeinfo.pmpprofile"),
                ),
            ],
        ),
        migrations.CreateModel(
            name="WishlistItem",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("company", models.CharField(max_length=120)),
                ("role", models.CharField(max_length=120)),
                ("priority", models.PositiveSmallIntegerField(default=3)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "user",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="wishlist_items", to="menteeinfo.pmpprofile"),
                ),
            ],
        ),
        migrations.CreateModel(
            name="ResumeFeedback",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("feedback_text", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "assignment",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="feedback_entries", to="menteeinfo.reviewassignment"),
                ),
                (
                    "version",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="feedback_entries", to="menteeinfo.resumeversion"),
                ),
            ],
        ),
    ]
