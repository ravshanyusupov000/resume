from rest_framework import serializers
from .models import Profile, Skill, Experience, Education, Project, ContactMessage


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name", "level", "order"]


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = [
            "id", "company", "role", "location",
            "start_date", "end_date", "is_current",
            "description", "order",
        ]


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = [
            "id", "school", "degree", "field",
            "start_date", "end_date", "description", "order",
        ]


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            "id", "title", "short_description", "description",
            "tech_stack", "github_url", "live_url",
            "is_featured", "order",
        ]


class ProfileSerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)
    experiences = ExperienceSerializer(many=True, read_only=True)
    educations = EducationSerializer(many=True, read_only=True)
    projects = ProjectSerializer(many=True, read_only=True)

    class Meta:
        model = Profile
        fields = [
            "id", "full_name", "title", "summary",
            "email", "phone", "location",
            "github_url", "linkedin_url", "telegram_url", "website_url",
            "avatar", "updated_at",
            "skills", "experiences", "educations", "projects",
        ]


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ["id", "name", "email", "subject", "message", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_message(self, value: str):
        if len(value.strip()) < 10:
            raise serializers.ValidationError("Xabar juda qisqa. Kamida 10 ta belgi bo‘lsin.")
        return value
