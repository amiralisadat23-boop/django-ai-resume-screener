from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import CandidateMatch, Job, Resume
from .serializers import CandidateMatchSerializer, JobSerializer, ResumeSerializer
from .services import score_resume

class OwnedViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]

class ResumeViewSet(OwnedViewSet):
    serializer_class = ResumeSerializer
    search_fields = ["candidate_name", "email"]
    ordering_fields = ["created_at"]
    def get_queryset(self):
        return Resume.objects.filter(owner=self.request.user).order_by("-created_at")
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class JobViewSet(OwnedViewSet):
    serializer_class = JobSerializer
    search_fields = ["title", "company", "description"]
    ordering_fields = ["created_at", "title"]
    def get_queryset(self):
        return Job.objects.filter(owner=self.request.user).order_by("-created_at")
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class CandidateMatchViewSet(OwnedViewSet):
    serializer_class = CandidateMatchSerializer
    http_method_names = ["get", "post", "head", "options"]
    def get_queryset(self):
        return CandidateMatch.objects.filter(resume__owner=self.request.user, job__owner=self.request.user)
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        resume = serializer.validated_data["resume"]
        job = serializer.validated_data["job"]
        if resume.owner_id != request.user.id or job.owner_id != request.user.id:
            return Response({"detail":"Resume and job must belong to the authenticated user."}, status=status.HTTP_403_FORBIDDEN)
        score, explanation = score_resume(resume, job)
        match, _ = CandidateMatch.objects.update_or_create(
            resume=resume, job=job, defaults={"score":score, "explanation":explanation}
        )
        return Response(self.get_serializer(match).data, status=status.HTTP_201_CREATED)
