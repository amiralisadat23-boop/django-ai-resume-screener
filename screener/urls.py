from rest_framework.routers import DefaultRouter
from .views import CandidateMatchViewSet, JobViewSet, ResumeViewSet
router = DefaultRouter()
router.register("resumes", ResumeViewSet, basename="resume")
router.register("jobs", JobViewSet, basename="job")
router.register("matches", CandidateMatchViewSet, basename="match")
urlpatterns = router.urls
