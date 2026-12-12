from rest_framework import permissions, serializers, viewsets
from rest_framework.decorators import action
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from .models import Application, Job

class JobSerializer(serializers.ModelSerializer):
    applications_count=serializers.IntegerField(source="applications.count",read_only=True)
    class Meta: model=Job; fields="__all__"; read_only_fields=["id","employer","created_at","applications_count"]

class ApplicationSerializer(serializers.ModelSerializer):
    job_title=serializers.CharField(source="job.title",read_only=True)
    class Meta: model=Application; fields="__all__"; read_only_fields=["id","applicant","created_at","updated_at","job_title"]

class JobViewSet(viewsets.ModelViewSet):
    queryset=Job.objects.all(); serializer_class=JobSerializer
    def perform_create(self,serializer):
        serializer.save(employer=self.request.user if self.request.user.is_authenticated else None)
    @action(detail=False,methods=["get"],permission_classes=[permissions.AllowAny])
    def stats(self,request):
        return Response({"open_jobs":Job.objects.filter(is_open=True).count(),"applications":Application.objects.count(),
          "by_status":{s:Application.objects.filter(status=s).count() for s,_ in Application.Status.choices}})

class ApplicationViewSet(viewsets.ModelViewSet):
    queryset=Application.objects.select_related("job").all(); serializer_class=ApplicationSerializer
    parser_classes=[MultiPartParser,FormParser,JSONParser]
    def get_permissions(self):
        # Anyone can apply; only authenticated users (employers) change status/delete.
        if self.action in ("create","list","retrieve"): return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
    def perform_create(self,serializer):
        serializer.save(applicant=self.request.user if self.request.user.is_authenticated else None)
