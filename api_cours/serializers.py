from rest_framework import serializers
from .models import Cours

class CoursSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cours
        fields = '__all__' # On expose tous les champs (id, titre, nom_programmation, prix)