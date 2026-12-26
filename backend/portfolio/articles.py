from math import ceil

from django.utils import timezone
from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound
from rest_framework import serializers, viewsets

from .models import Article


def highlight_code(code, language, attrs):
    try:
        lexer = get_lexer_by_name(language)
    except ClassNotFound:
        return ""  # MarkdownIt escapes unrecognized code blocks
    return highlight(code, lexer, HtmlFormatter(nowrap=True, noclasses=True, style="monokai"))


markdown = MarkdownIt("commonmark", {"html": False, "highlight": highlight_code}).enable("table")


def published_articles():
    return Article.objects.filter(is_published=True, published_at__lte=timezone.now())


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ("slug", "published_at", "cover")

    def to_representation(self, obj):
        data = super().to_representation(obj)
        data["tags"] = [tag.strip() for tag in obj.tags.split(",") if tag.strip()]
        for lang in ("ru", "en"):
            body = getattr(obj, "body_" + lang)
            data[lang] = {
                "title": getattr(obj, "title_" + lang),
                "summary": getattr(obj, "summary_" + lang),
                "category": obj.category if lang == "ru" else obj.category_en,
                "minutes": max(1, ceil(len(body.split()) / 200)),
            }
            if self.context.get("detail"):
                data[lang]["html"] = markdown.render(body)
        return data


class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ArticleSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return published_articles()

    def get_serializer_context(self):
        return {**super().get_serializer_context(), "detail": self.action == "retrieve"}
