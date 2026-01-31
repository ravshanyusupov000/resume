from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

from rest_framework import viewsets, mixins
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Profile, Project, ContactMessage
from .serializers import (
    ProfileSerializer, ProjectSerializer, ContactMessageSerializer
)

def home(request):
    profile = Profile.objects.order_by("-updated_at").first()
    projects = Project.objects.filter(profile=profile)[:6] if profile else []
    return render(request, "resume/index.html", {"profile": profile, "projects": projects})


def resume_page(request):
    profile = Profile.objects.order_by("-updated_at").first()
    return render(request, "resume/resume.html", {"profile": profile})


def projects_page(request):
    profile = Profile.objects.order_by("-updated_at").first()
    projects = Project.objects.filter(profile=profile) if profile else []
    return render(request, "resume/projects.html", {"profile": profile, "projects": projects})


def contact_page(request):
    profile = Profile.objects.order_by("-updated_at").first()

    if request.method == "POST":
        print("POST KELDI:", dict(request.POST))

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message_text = request.POST.get("message", "").strip()

        print("name:", name)
        print("email:", email)
        print("subject:", subject)
        print("message:", message_text)

        ContactMessage.objects.create(
            name=name or "NoName",
            email=email or "no@mail.com",
            subject=subject,
            message=message_text or "EMPTY MESSAGE TEST"
        )
        messages.success(request, "Message sent")
        return redirect("contact")

    return render(request, "resume/contact.html", {"profile": profile})

class ProfileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Profile.objects.all().order_by("-updated_at")
    serializer_class = ProfileSerializer

    @action(detail=False, methods=["get"])
    def latest(self, request):
        obj = self.get_queryset().first()
        if not obj:
            return Response({"detail": "No profile yet"}, status=404)
        return Response(self.get_serializer(obj).data)


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.select_related("profile").all()
    serializer_class = ProjectSerializer

    @action(detail=False, methods=["get"])
    def featured(self, request):
        qs = self.get_queryset().filter(is_featured=True)
        return Response(self.get_serializer(qs, many=True).data)


class ContactMessageCreateViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
