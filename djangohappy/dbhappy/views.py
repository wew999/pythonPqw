from rest_framework import viewsets
from .models import Inpform
from .serializers import InpSerializer

class InpViewSet(viewsets.ModelViewSet):
    queryset = Inpform.objects.all()
    serializer_class = InpSerializer