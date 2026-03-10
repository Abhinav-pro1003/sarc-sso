from django.contrib import admin
from django.urls import path, include
from menteeinfo import views
from menteeinfo import api_views

urlpatterns = [
    path('', views.index, name='index'),
    # path('registration/', views.register), 
    # path('registration/regcom/', views.menteereg),  
    # path('akshat', views.export, name="export"),  
    path('mentorReg', views.mentorReg, name='mentorReg'),
    # path('api/thanks', views.testapi, name="testapio"), 
    path('phonehome', views.phonehome, name='phonehome'),
    path("api/pmp/register/", api_views.PMPRegisterRelayView.as_view(), name="pmp-register"),
    path("api/pmp/me/", api_views.PMPMeView.as_view(), name="pmp-me"),
    path("api/pmp/mentors/", api_views.MentorListCreateView.as_view(), name="mentors"),
    path("api/pmp/sessions/", api_views.SessionListCreateView.as_view(), name="sessions"),
    path("api/pmp/wishlist/", api_views.WishlistListCreateView.as_view(), name="wishlist"),
    path("api/resume/upload/", api_views.ResumeUploadView.as_view(), name="resume-upload"),
    path("api/resume/versions/", api_views.ResumeVersionsView.as_view(), name="resume-versions"),
    path("api/resume/feedback/", api_views.AddFeedbackView.as_view(), name="resume-feedback"),
    path("api/resume/feedback-history/", api_views.FeedbackHistoryView.as_view(), name="resume-feedback-history"),
]
