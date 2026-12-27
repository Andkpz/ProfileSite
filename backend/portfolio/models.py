from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator, URLValidator
from django.db import models

def string_list(value):
    if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
        raise ValidationError("Введите JSON-массив непустых строк, например [\"Python\", \"Go\"].")

telegram_validator = RegexValidator(r"^@?[A-Za-z0-9_]{1,32}$", message="Укажите username без ссылки, с @ или без него.")
web_url_validator = URLValidator(schemes=["http", "https"])

class Profile(models.Model):
    """Single public profile; sensitive/admin user data is not exposed."""
    id = models.PositiveSmallIntegerField(primary_key=True, default=1, editable=False)
    role = models.CharField("Специализация", max_length=160)
    telegram_username = models.CharField("Telegram username", max_length=33, blank=True, validators=[telegram_validator])
    hero1_ru = models.CharField("Заголовок, строка 1 (RU)", max_length=150)
    hero1_en = models.CharField("Heading line 1 (EN)", max_length=150)
    hero2_ru = models.CharField("Заголовок, строка 2 (RU)", max_length=150)
    hero2_en = models.CharField("Heading line 2 (EN)", max_length=150)
    hero_desc_ru = models.TextField("Вступление (RU)")
    hero_desc_en = models.TextField("Introduction (EN)")
    approach_ru = models.CharField("Подход (RU)", max_length=160)
    approach_en = models.CharField("Approach (EN)", max_length=160)
    about_headline_ru = models.TextField("О себе, заголовок (RU)")
    about_headline_en = models.TextField("About heading (EN)")
    about_desc_ru = models.TextField("О себе (RU)")
    about_desc_en = models.TextField("About (EN)")
    contact_title_ru = models.CharField("Контактный заголовок (RU)", max_length=160)
    contact_title_en = models.CharField("Contact heading (EN)", max_length=160)
    contact_desc_ru = models.TextField("Контактный текст (RU)")
    contact_desc_en = models.TextField("Contact text (EN)")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Профиль и контакты"
        verbose_name_plural = "Профиль и контакты"
        constraints = [models.CheckConstraint(condition=models.Q(id=1), name="portfolio_single_profile")]

    def __str__(self):
        return "Профиль разработчика"

class Project(models.Model):
    THEMES = [("security", "Security"), ("ml", "Machine learning"), ("cinema", "Cinema")]
    slug = models.SlugField(unique=True, max_length=100)
    name = models.CharField("Название", max_length=200)
    type = models.CharField("Направление", max_length=120)
    theme = models.CharField("Стиль иллюстрации", max_length=25, choices=THEMES, default="security")
    stack = models.JSONField("Технологии", default=list, blank=True, validators=[string_list])
    short_ru = models.TextField("Краткое описание (RU)")
    short_en = models.TextField("Short description (EN)")
    problem_ru = models.TextField("Задача (RU)")
    problem_en = models.TextField("Problem (EN)")
    solution_ru = models.TextField("Решение (RU)")
    solution_en = models.TextField("Solution (EN)")
    role_ru = models.TextField("Мой вклад (RU)")
    role_en = models.TextField("My contribution (EN)")
    features_ru = models.JSONField("Функциональность (RU)", default=list, blank=True, validators=[string_list])
    features_en = models.JSONField("Features (EN)", default=list, blank=True, validators=[string_list])
    flow_ru = models.JSONField("Архитектура (RU)", default=list, blank=True, validators=[string_list])
    flow_en = models.JSONField("Architecture (EN)", default=list, blank=True, validators=[string_list])
    note_ru = models.TextField("Примечание (RU)", blank=True)
    note_en = models.TextField("Note (EN)", blank=True)
    image_url = models.URLField("URL скриншота", blank=True, max_length=600, validators=[web_url_validator])
    github_url = models.URLField("GitHub", blank=True, max_length=400, validators=[web_url_validator])
    demo_url = models.URLField("Демонстрация", blank=True, max_length=400, validators=[web_url_validator])
    order = models.PositiveIntegerField("Порядок", default=0)
    is_published = models.BooleanField("Опубликовано", default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"

    def __str__(self):
        return self.name

class Service(models.Model):
    ICONS = [("web", "Web"), ("api", "API"), ("automation", "Automation")]
    slug = models.SlugField(unique=True)
    title_ru = models.CharField("Название (RU)", max_length=160)
    title_en = models.CharField("Title (EN)", max_length=160)
    desc_ru = models.TextField("Описание (RU)")
    desc_en = models.TextField("Description (EN)")
    stack = models.CharField("Технологии", max_length=120, blank=True)
    price_from = models.PositiveIntegerField("Цена от, ₽", null=True, blank=True)
    icon = models.CharField("Значок", max_length=20, choices=ICONS, default="web")
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    class Meta:
        ordering = ["order", "slug"]
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
    def __str__(self):
        return self.title_ru

class Skill(models.Model):
    CATEGORIES = [("backend", "Backend"), ("frontend", "Frontend"), ("tools", "Tools")]
    name = models.CharField("Технология", max_length=80)
    category = models.CharField("Категория", max_length=20, choices=CATEGORIES)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    class Meta:
        ordering = ["category", "order", "name"]
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"
        constraints = [models.UniqueConstraint(fields=["category", "name"], name="unique_portfolio_skill")]
    def __str__(self):
        return self.name

from django.utils import timezone


class Article(models.Model):
    slug = models.SlugField("Адрес", unique=True, max_length=150)
    title_ru = models.CharField("Заголовок RU", max_length=180)
    title_en = models.CharField("Заголовок EN", max_length=180)
    summary_ru = models.TextField("Анонс RU", max_length=320)
    summary_en = models.TextField("Анонс EN", max_length=320)
    body_ru = models.TextField("Текст RU", help_text="Markdown. Для кода укажите язык после трёх обратных кавычек.")
    body_en = models.TextField("Текст EN", help_text="Markdown")
    cover = models.URLField("URL обложки", blank=True)
    category = models.CharField("Категория RU", max_length=80)
    category_en = models.CharField("Категория EN", max_length=80)
    tags = models.CharField("Теги через запятую", max_length=240, blank=True)
    published_at = models.DateTimeField("Дата публикации", default=timezone.now)
    is_published = models.BooleanField("Публиковать", default=False)

    class Meta:
        ordering = ["-published_at", "-pk"]
        verbose_name = "статья"
        verbose_name_plural = "Статьи"

    def __str__(self):
        return self.title_ru


class ProjectPhoto(models.Model):
    project = models.ForeignKey(Project, related_name="photos", on_delete=models.CASCADE)
    image = models.ImageField("Фото", upload_to="projects/")
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        ordering = ["order", "pk"]
        verbose_name = "Фотография"
        verbose_name_plural = "Фотографии проекта"
