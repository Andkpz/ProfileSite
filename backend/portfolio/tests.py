from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.exceptions import ValidationError
from django.test import TestCase
from .models import Profile, Project, Skill

class PortfolioAPITests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_portfolio", verbosity=0)

    def test_photo_visibility_and_order(self):
        project = Project.objects.get(slug="maincinema")
        photo, other, last = project.photos.all()
        urls = self.client.get("/api/v1/projects/maincinema/").json()["photos"]
        self.assertEqual(urls, [f"/api/photos/{photo.pk}", f"/api/photos/{other.pk}", f"/api/photos/{last.pk}"])
        path = f"/api/v1/photos/{photo.pk}/"
        self.assertEqual(self.client.get(path)["Content-Type"], "image/png")
        project.is_published = False
        project.save()
        self.assertEqual(self.client.get(path).status_code, 404)

    def test_gallery_upgrade(self):
        for project in Project.objects.all():
            project.photos.filter(order__gt=0).delete()
        for _ in range(2):
            call_command("seed_portfolio", screenshots=True)
            for project in Project.objects.all():
                self.assertEqual(list(project.photos.values_list("order", flat=True)), [0, 1, 2])

    def test_seed_and_bilingual_api(self):
        r = self.client.get("/api/v1/portfolio/")
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertEqual(len(data["projects"]), 3)
        self.assertEqual(len(data["services"]), 3)
        self.assertTrue(data["profile"]["ru"]["heroDesc"])
        self.assertTrue(data["profile"]["en"]["heroDesc"])
        self.assertTrue(data["skills"])

    def test_admin_edits_preserved_and_exposed(self):
        profile = Profile.objects.get(pk=1)
        profile.telegram_username = "@example_contact"
        profile.hero1_ru = "Новый заголовок"
        profile.save()
        call_command("seed_portfolio", verbosity=0)
        data = self.client.get("/api/v1/profile/").json()
        self.assertEqual(data["telegram_username"], "@example_contact")
        self.assertEqual(data["ru"]["hero1"], "Новый заголовок")

    def test_draft_is_not_exposed(self):
        p = Project.objects.get(slug="maincinema")
        p.is_published = False
        p.save()
        self.assertEqual(self.client.get("/api/v1/projects/maincinema/").status_code, 404)
        self.assertNotIn("maincinema", [p["slug"] for p in self.client.get("/api/v1/portfolio/").json()["projects"]])

    def test_public_api_is_read_only(self):
        self.assertEqual(self.client.post("/api/v1/projects/", {"name": "Unauthorized"}).status_code, 405)
        self.assertEqual(self.client.delete("/api/v1/projects/maincinema/").status_code, 405)
        self.assertEqual(self.client.patch("/api/v1/profile/", {"telegram_username":"attacker"}).status_code, 405)

    def test_detail_and_404(self):
        self.assertEqual(self.client.get("/api/v1/projects/phishing-detector/").json()["name"], "Phishing URL Detector")
        self.assertEqual(self.client.get("/api/v1/projects/does-not-exist/").status_code, 404)

    def test_field_validation(self):
        profile = Profile.objects.get(pk=1)
        profile.telegram_username = "https://example.test/"
        with self.assertRaises(ValidationError):
            profile.full_clean()
        project = Project.objects.get(slug="maincinema")
        project.stack = {"invalid": "shape"}
        with self.assertRaises(ValidationError):
            project.full_clean()

    def test_admin_requires_login(self):
        self.assertEqual(self.client.get("/admin/portfolio/project/").status_code, 302)
        admin = get_user_model().objects.create_superuser(username="test-admin", email="test@example.test", password="Example-test-password-23")
        self.client.force_login(admin)
        self.assertEqual(self.client.get("/admin/portfolio/project/").status_code, 200)
        self.assertEqual(self.client.get("/admin/portfolio/profile/1/change/").status_code, 200)

    def test_sample_articles(self):
        from .models import Article
        posts = self.client.get("/api/v1/portfolio/").json()["articles"]
        self.assertEqual(len(posts), 3)
        for post in posts:
            detail = self.client.get(f"/api/v1/articles/{post['slug']}/").json()
            for lang in ("ru", "en"):
                self.assertIn("<h2>", detail[lang]["html"])
        Article.objects.update(is_published=False)
        call_command("seed_portfolio", articles=True)
        self.assertEqual(Article.objects.count(), 3)
        self.assertFalse(Article.objects.filter(is_published=True).exists())

    def test_article_visibility_and_markdown(self):
        from .models import Article
        from django.utils import timezone
        from datetime import timedelta
        Article.objects.update(is_published=False)
        post = Article.objects.create(slug="sample", body_ru="**ok** <script>alert(1)</script>")
        url = "/api/v1/articles/sample/"
        self.assertEqual(self.client.get(url).status_code, 404)
        post.is_published = True
        post.published_at = timezone.now() + timedelta(days=1)
        post.save()
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.get("/api/v1/portfolio/").json()["articles"], [])
        post.published_at = timezone.now()
        post.save()
        html = self.client.get(url).json()["ru"]["html"]
        self.assertIn("<strong>ok</strong>", html)
        self.assertNotIn("<script>", html)
        self.assertNotIn("html", self.client.get("/api/v1/articles/").json()[0]["ru"])
