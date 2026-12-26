from rest_framework import serializers
from .models import Profile, Project, Service, Skill

class ProfileSerializer(serializers.ModelSerializer):
    ru = serializers.SerializerMethodField()
    en = serializers.SerializerMethodField()
    class Meta:
        model = Profile
        fields = ("role", "telegram_username", "ru", "en")
    def localized(self, obj, lang):
        fields = {
            "hero1": "hero1", "hero2": "hero2", "heroDesc": "hero_desc",
            "approach": "approach", "aboutHeadline": "about_headline",
            "aboutDesc": "about_desc", "contactTitle": "contact_title", "contactDesc": "contact_desc"
        }
        return {key: getattr(obj, f"{field}_{lang}") for key, field in fields.items()}
    def get_ru(self, obj):
        return self.localized(obj, "ru")
    def get_en(self, obj):
        return self.localized(obj, "en")

class ProjectSerializer(serializers.ModelSerializer):
    ru = serializers.SerializerMethodField()
    en = serializers.SerializerMethodField()
    class Meta:
        model = Project
        fields = ("slug", "name", "type", "theme", "stack", "image_url", "github_url", "demo_url", "ru", "en")
    def localized(self, obj, lang):
        return {field: getattr(obj, f"{field}_{lang}") for field in ("short", "problem", "solution", "role", "features", "flow", "note")}
    def get_ru(self, obj):
        return self.localized(obj, "ru")
    def get_en(self, obj):
        return self.localized(obj, "en")

class ServiceSerializer(serializers.ModelSerializer):
    ru = serializers.SerializerMethodField()
    en = serializers.SerializerMethodField()
    class Meta:
        model = Service
        fields = ("slug", "icon", "stack", "ru", "en")
    def get_ru(self, obj):
        return {"title": obj.title_ru, "desc": obj.desc_ru}
    def get_en(self, obj):
        return {"title": obj.title_en, "desc": obj.desc_en}

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ("name", "category")
