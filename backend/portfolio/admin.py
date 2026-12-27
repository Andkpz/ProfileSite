from django import forms
from django.core.validators import FileExtensionValidator
from django.contrib import admin
from .models import Profile, Project, Service, Skill, ProjectPhoto

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    readonly_fields = ("updated_at",)
    fieldsets = (
        ("Контакты", {"fields": ("role", "telegram_username", "updated_at")}),
        ("Русская версия", {"fields": ("hero1_ru", "hero2_ru", "hero_desc_ru", "approach_ru", "about_headline_ru", "about_desc_ru", "contact_title_ru", "contact_desc_ru")}),
        ("English version", {"fields": ("hero1_en", "hero2_en", "hero_desc_en", "approach_en", "about_headline_en", "about_desc_en", "contact_title_en", "contact_desc_en")}),
    )
    def has_add_permission(self, request):
        return super().has_add_permission(request) and not Profile.objects.exists()
    def has_delete_permission(self, request, obj=None):
        return False

class PhotoForm(forms.ModelForm):
    image = forms.ImageField(label="Фото", widget=forms.FileInput, validators=[
        FileExtensionValidator(["png", "jpg", "jpeg", "webp", "gif", "avif"])
    ])


class PhotoInline(admin.TabularInline):
    model = ProjectPhoto
    form = PhotoForm
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    inlines = [PhotoInline]
    list_display = ("name", "type", "order", "is_published", "updated_at")
    list_editable = ("order", "is_published")
    list_filter = ("is_published", "theme")
    search_fields = ("name", "slug", "short_ru", "short_en")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("updated_at",)
    fieldsets = (
        ("Основные данные", {"fields": ("name", "slug", "type", "theme", "stack", "order", "is_published", "updated_at")}),
        ("Ссылки", {"fields": ("image_url", "github_url", "demo_url")}),
        ("Русская версия", {"fields": ("short_ru", "problem_ru", "solution_ru", "role_ru", "features_ru", "flow_ru", "note_ru")}),
        ("English version", {"fields": ("short_en", "problem_en", "solution_en", "role_en", "features_en", "flow_en", "note_en")}),
    )

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title_ru", "title_en", "order", "is_published")
    list_editable = ("order", "is_published")
    list_filter = ("is_published",)
    prepopulated_fields = {"slug": ("title_en",)}
    search_fields = ("title_ru", "title_en")

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "order", "is_published")
    list_editable = ("order", "is_published")
    list_filter = ("category", "is_published")
    search_fields = ("name",)

from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title_ru", "category", "published_at", "is_published")
    list_filter = ("is_published", "category")
    search_fields = ("title_ru", "title_en", "tags")
    prepopulated_fields = {"slug": ("title_en",)}
    fieldsets = (
        ("Русский", {"fields": ("title_ru", "category", "summary_ru", "body_ru")}),
        ("English", {"fields": ("title_en", "category_en", "summary_en", "body_en")}),
        ("Публикация", {"fields": ("slug", "cover", "tags", "published_at", "is_published")}),
    )
