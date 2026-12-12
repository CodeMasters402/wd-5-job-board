from django.core.management.base import BaseCommand
from jobs.models import Application, Job
JOBS=[("Senior Data Engineer","CodeMasters","Lahore / Remote","full-time","PKR 350k–500k","Build batch and streaming pipelines for client data platforms.","Python,PostgreSQL,dbt,Prefect"),
("Frontend Developer (Next.js)","PixelWorks","Remote","remote","$2,000–3,000/mo","Ship fast, accessible marketing and dashboard UIs.","Next.js,TypeScript,Tailwind"),
("Data Analyst","RetailIQ","Karachi","full-time","PKR 180k–250k","Turn sales data into weekly decisions for store managers.","SQL,Python,Streamlit"),
("Backend Developer (Django)","HealthStack","Islamabad / Hybrid","full-time","PKR 300k–420k","APIs for clinic scheduling and patient records.","Django REST,PostgreSQL,JWT"),
("Product Designer","FinEdge","Remote","contract","$40/hr","Design onboarding flows for a fintech app.","Figma,Design Systems"),
("DevOps Engineer","CloudNine","Remote","remote","$2,500–3,500/mo","CI/CD and observability for a SaaS platform.","AWS,Terraform,GitHub Actions")]
class Command(BaseCommand):
    def handle(self,*a,**k):
        jobs=[]
        for t,c,l,jt,s,d,sk in JOBS:
            job,_=Job.objects.get_or_create(title=t,company=c,defaults=dict(location=l,job_type=jt,salary=s,description=d,skills=sk)); jobs.append(job)
        demo=[("Ayesha Khan","ayesha@example.com","interview"),("Ali Raza","ali@example.com","screening"),("Sara Ahmed","sara@example.com","applied"),("Bilal Hussain","bilal@example.com","offer")]
        for i,(n,e,st) in enumerate(demo):
            Application.objects.get_or_create(job=jobs[i%len(jobs)],email=e,defaults=dict(name=n,status=st,cover_letter="Excited to apply."))
        self.stdout.write(f"Seeded {Job.objects.count()} jobs, {Application.objects.count()} applications")
