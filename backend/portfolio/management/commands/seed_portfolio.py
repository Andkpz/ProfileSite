from django.core.files import File
import json
from pathlib import Path
from django.core.management.base import BaseCommand
from django.db import transaction
from portfolio.models import Profile, Project, Service, Skill

class Command(BaseCommand):
    help = "Add original portfolio content without overwriting existing records."

    def add_arguments(self, parser):
        parser.add_argument("--screenshots", action="store_true", help="Fill missing GitHub links and screenshots on existing projects")

    @transaction.atomic
    def handle(self, *args, **options):
        data = json.loads((Path(__file__).resolve().parents[2] / "data" / "initial_content.json").read_text(encoding="utf-8"))
        Profile.objects.get_or_create(pk=1, defaults=data["profile"])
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
                if obj.github_url == project["github_url"] and not obj.image_url and not obj.photos.exists():
                    path = Path(__file__).resolve().parents[2] / "data" / "screens" / f"{repo}.png"
                    with path.open("rb") as source:
                        obj.photos.create(image=File(source, name=path.name))
        for service in data["services"]:
            fields = {k: v for k, v in service.items() if k not in ("slug", "ru", "en")}
            for lang in ("ru", "en"):
                fields.update({f"{k}_{lang}": v for k,v in service[lang].items()})
            Service.objects.get_or_create(slug=service["slug"], defaults=fields)
        for skill in data["skills"]:
            Skill.objects.get_or_create(category=skill["category"], name=skill["name"], defaults={"order": skill["order"]})
        self.stdout.write(self.style.SUCCESS("Portfolio content initialized (existing edits preserved)."))
