from rest_framework import serializers
from .models import CandidateMatch, Job, Resume

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ["id", "candidate_name", "email", "file", "extracted_text", "created_at"]
        read_only_fields = ["id", "extracted_text", "created_at"]

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = ["id", "title", "company", "description", "required_skills", "created_at"]
        read_only_fields = ["id", "created_at"]

class CandidateMatchSerializer(serializers.ModelSerializer):
    resume_name = serializers.CharField(source="resume.candidate_name", read_only=True)
    job_title = serializers.CharField(source="job.title", read_only=True)
    class Meta:
        model = CandidateMatch
        fields = ["id", "resume", "job", "resume_name", "job_title", "score", "explanation", "created_at"]
        read_only_fields = ["id", "score", "explanation", "created_at"]
