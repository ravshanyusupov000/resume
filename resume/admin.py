from django.contrib import admin
from .models import Profile, Skill, Experience, Education, Project, ContactMessage


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 0


class ExperienceInline(admin.TabularInline):
    model = Experience
    extra = 0


class EducationInline(admin.TabularInline):
    model = Education
    extra = 0


class ProjectInline(admin.TabularInline):
    model = Project
    extra = 0


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "title", "updated_at")
    inlines = [SkillInline, ExperienceInline, EducationInline, ProjectInline]


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read",)
    search_fields = ("name", "email", "subject", "message")


admin.site.register(Project)
