from django.http import FileResponse
from django.shortcuts import get_object_or_404
from .models import ProjectPhoto
from .articles import ArticleSerializer, published_articles
from rest_framework import generics, viewsets
from rest_framework.exceptions import APIException
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Profile, Project, Service, Skill
from .serializers import ProfileSerializer, ProjectSerializer, ServiceSerializer, SkillSerializer

class PortfolioNotConfigured(APIException):
    status_code = 503
    default_detail = "Portfolio not configured. Run python manage.py seed_portfolio."

def profile_instance():
    profile = Profile.objects.filter(pk=1).first()
    if not profile:
        raise PortfolioNotConfigured()
    return profile

class ProfileView(APIView):
    def get(self, request):
        return Response(ProfileSerializer(profile_instance()).data)

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.filter(is_published=True).prefetch_related("photos")
    serializer_class = ProjectSerializer
    lookup_field = "slug"

class ServiceList(generics.ListAPIView):
    queryset = Service.objects.filter(is_published=True)
    serializer_class = ServiceSerializer

class SkillList(generics.ListAPIView):
    queryset = Skill.objects.filter(is_published=True)
    serializer_class = SkillSerializer

class PortfolioView(APIView):
    def get(self, request):
        return Response({
            "articles": ArticleSerializer(published_articles(), many=True).data,
            "profile": ProfileSerializer(profile_instance()).data,
            "projects": ProjectSerializer(Project.objects.filter(is_published=True).prefetch_related("photos"), many=True).data,
            "services": ServiceSerializer(Service.objects.filter(is_published=True), many=True).data,
            "skills": SkillSerializer(Skill.objects.filter(is_published=True), many=True).data,
        })



def project_photo(request, pk):
    photo = get_object_or_404(ProjectPhoto, pk=pk, project__is_published=True)
    return FileResponse(photo.image.open("rb"))
