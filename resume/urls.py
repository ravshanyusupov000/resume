from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r"profiles", views.ProfileViewSet, basename="profiles")
router.register(r"projects", views.ProjectViewSet, basename="projects")
router.register(r"contact", views.ContactMessageCreateViewSet, basename="contact")

urlpatterns = [
    path("", views.home, name="home"),
    path("resume/", views.resume_page, name="resume"),
    path("projects/", views.projects_page, name="projects"),
    path("contact/", views.contact_page, name="contact"),
    path("api/", include(router.urls)),
]
