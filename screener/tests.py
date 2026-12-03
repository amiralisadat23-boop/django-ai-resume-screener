from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Job, Resume
from .services import score_resume

class MatchingServiceTests(TestCase):
    def test_keyword_baseline_score(self):
        user = get_user_model().objects.create_user(username="tester", password="safe-test-password")
        job = Job.objects.create(owner=user, title="Backend", description="Python Django REST API", required_skills=["Python", "Django"])
        resume = Resume.objects.create(owner=user, candidate_name="Candidate", file="resumes/sample.pdf", extracted_text="Python Django developer")
        score, explanation = score_resume(resume, job)
        self.assertGreater(score, 0)
        self.assertIn("Python", explanation)
