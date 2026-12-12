from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APITestCase
from .models import Application, Job

class JobBoardTests(APITestCase):
    def setUp(self):
        self.user=User.objects.create_user("employer",password="test-pass-123")
        self.job=Job.objects.create(title="Data Engineer",company="CodeMasters",description="Build pipelines",skills="Python,SQL")
    def test_public_job_list_and_stats(self):
        self.assertEqual(self.client.get("/api/jobs/").status_code,200)
        r=self.client.get("/api/jobs/stats/"); self.assertEqual(r.data["open_jobs"],1)
    def test_apply_with_cv_upload(self):
        cv=SimpleUploadedFile("cv.pdf",b"%PDF-1.4 test",content_type="application/pdf")
        r=self.client.post("/api/applications/",{"job":self.job.id,"name":"Ayesha Khan","email":"ayesha@example.com","cv":cv},format="multipart")
        self.assertEqual(r.status_code,201); self.assertEqual(Application.objects.count(),1)
        self.assertTrue(Application.objects.first().cv.name.endswith("cv.pdf"))
    def test_jwt_required_for_status_change(self):
        app=Application.objects.create(job=self.job,name="Ali",email="ali@example.com")
        self.assertIn(self.client.patch(f"/api/applications/{app.id}/",{"status":"interview"},format="json").status_code,(401,403))
        token=self.client.post("/api/auth/token/",{"username":"employer","password":"test-pass-123"},format="json").data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        r=self.client.patch(f"/api/applications/{app.id}/",{"status":"interview"},format="json")
        self.assertEqual(r.status_code,200); app.refresh_from_db(); self.assertEqual(app.status,"interview")
    def test_swagger_schema(self):
        self.assertEqual(self.client.get("/api/schema/").status_code,200)
