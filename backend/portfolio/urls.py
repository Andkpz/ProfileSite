from .views import project_photo
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileView, ProjectViewSet, ServiceList, SkillList, PortfolioView
from .articles import ArticleViewSet
router = DefaultRouter()
router.register('articles', ArticleViewSet, basename='article')
router.register("projects", ProjectViewSet, basename="project")
urlpatterns = [
    path("photos/<int:pk>/", project_photo),
    path("portfolio/", PortfolioView.as_view(), name="portfolio"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("services/", ServiceList.as_view(), name="services"),
    path("skills/", SkillList.as_view(), name="skills"),
    path("", include(router.urls)),
]

