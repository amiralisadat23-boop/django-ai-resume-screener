from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Job", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=180)), ("company", models.CharField(blank=True, max_length=180)),
            ("description", models.TextField()), ("required_skills", models.JSONField(blank=True, default=list)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="jobs", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name="Resume", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("candidate_name", models.CharField(blank=True, max_length=180)), ("email", models.EmailField(blank=True, max_length=254)),
            ("file", models.FileField(upload_to="resumes/%Y/%m/")), ("extracted_text", models.TextField(blank=True)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="resumes", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name="CandidateMatch", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("score", models.FloatField(default=0)), ("explanation", models.TextField(blank=True)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("job", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="matches", to="screener.job")),
            ("resume", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="matches", to="screener.resume")),
        ], options={"ordering":["-score","-created_at"], "unique_together":{("resume","job")}}),
    ]
