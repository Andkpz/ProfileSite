from django.core.files import File
import json
from datetime import timedelta
from django.utils import timezone
from pathlib import Path
from django.core.management.base import BaseCommand
from django.db import transaction
from portfolio.models import Article, Profile, Project, Service, Skill

class Command(BaseCommand):
    help = "Add original portfolio content without overwriting existing records."

    def add_arguments(self, parser):
        parser.add_argument("--articles", action="store_true", help="Add missing sample articles")
        parser.add_argument("--screenshots", action="store_true", help="Fill missing GitHub links and screenshots on existing projects")

    @transaction.atomic
    def handle(self, *args, **options):
        data = json.loads((Path(__file__).resolve().parents[2] / "data" / "initial_content.json").read_text(encoding="utf-8"))
        _, new_profile = Profile.objects.get_or_create(pk=1, defaults=data["profile"])
        if options["articles"] or (new_profile and not Article.objects.exists()):
            fixture = Path(__file__).resolve().parents[2] / "fixtures" / "example_article.json"
            now = timezone.now()
            for days, example in enumerate(json.loads(fixture.read_text(encoding="utf-8"))):
                fields = example["fields"]
                fields["published_at"] = now - timedelta(days=days)
                Article.objects.get_or_create(slug=fields.pop("slug"), defaults=fields)
        for i, project in enumerate(data["projects"]):
            fields = {k: v for k, v in project.items() if k not in ("slug", "ru", "en")}
            for lang in ("ru", "en"):
                fields.update({f"{k}_{lang}": v for k,v in project[lang].items()})
            fields["order"] = i
            obj, created = Project.objects.get_or_create(slug=project["slug"], defaults=fields)
            if created or options["screenshots"]:
                repo = project["github_url"].split("/")[-1]
                if not obj.github_url:
                    obj.github_url = project["github_url"]
                    obj.save(update_fields=["github_url"])
                if obj.github_url == project["github_url"] and not obj.image_url:
                    folder = Path(__file__).resolve().parents[2] / "data" / "screens"
                    paths = [folder / f"{repo}{suffix}.png" for suffix in ("", "-2", "-3")]
                    photos = list(obj.photos.all())
                    if len(photos) >= len(paths):
                        continue
                    # Only extend an unchanged gallery from an earlier seed.
                    for photo, path in zip(photos, paths):
                        with photo.image.open("rb") as current:
                            if current.read(path.stat().st_size + 1) != path.read_bytes():
                                break
                    else:
                        for order, path in enumerate(paths[len(photos):], start=len(photos)):
                            with path.open("rb") as source:
                                obj.photos.create(image=File(source, name=path.name), order=order)
        for service in data["services"]:
            fields = {k: v for k, v in service.items() if k not in ("slug", "ru", "en")}
            for lang in ("ru", "en"):
                fields.update({f"{k}_{lang}": v for k,v in service[lang].items()})
            Service.objects.get_or_create(slug=service["slug"], defaults=fields)
        for skill in data["skills"]:
            Skill.objects.get_or_create(category=skill["category"], name=skill["name"], defaults={"order": skill["order"]})
        self.stdout.write(self.style.SUCCESS("Portfolio content initialized (existing edits preserved)."))
