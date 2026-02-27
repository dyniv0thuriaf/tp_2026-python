from rest_framework import viewsets
from .models import Cours
from .serializers import CoursSerializer

class CoursViewSet(viewsets.ModelViewSet):
    queryset = Cours.objects.all()
    serializer_class = CoursSerializer