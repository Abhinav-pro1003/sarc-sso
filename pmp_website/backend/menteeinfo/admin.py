# from django.contrib import admin
# from .views import exportMentor, exportMentee

# # from import_export.admin import ImportExportModelAdmin
# from .models import Registration, Mentee
# # Register your models here.
# # admin.site.register(Mentee)
# # admin.site.register(Mentor)
# # admin.site.register(temp)
# # admin.site.register(Registration)
# # class MentorAdmin(ImportExportModelAdmin):
# #     list_display = ('id', 'rollno', 'department', 'degree', 'graduation_year', 'workprofile', 'company', 'experience', 'field', 'specialization')
# class RegistrationAdmin(admin.ModelAdmin):
#     actions = ['export_data']

#     def export_data(self, request, queryset):
#         # Call the export function
#         response = exportMentor(request)
#         # Return the response to trigger the file download
#         return response

#     export_data.short_description = 'Export Selected Registrations'
    
# class MenteeAdmin(admin.ModelAdmin):
#     actions = ['export_data']

#     def export_data(self, request, queryset):
#         # Call the export function
#         response = exportMentee(request)
#         # Return the response to trigger the file download
#         return response

#     export_data.short_description = 'Export Selected Registrations'

# # Register the model and the custom admin
# admin.site.register(Mentee, MenteeAdmin)
# admin.site.register(Registration, RegistrationAdmin)


from django.contrib import admin

# from import_export.admin import ImportExportModelAdmin
from .models import (
    MentorshipSession,
    Mentee,
    PMPProfile,
    Registration,
    ResumeFeedback,
    ResumeSubmission,
    ResumeVersion,
    ReviewAssignment,
    SavedMentor,
    WishlistItem,
)

admin.site.register(Registration)
admin.site.register(Mentee)
admin.site.register(PMPProfile)
admin.site.register(SavedMentor)
admin.site.register(MentorshipSession)
admin.site.register(WishlistItem)
admin.site.register(ResumeSubmission)
admin.site.register(ResumeVersion)
admin.site.register(ReviewAssignment)
admin.site.register(ResumeFeedback)
