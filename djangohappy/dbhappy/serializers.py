from rest_framework import serializers
from .models import Inpform

class InpSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inpform
        fields = '__all__'