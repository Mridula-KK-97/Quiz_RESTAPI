from rest_framework import serializers
from .models import QuestionItems

class QuizSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestionItems
        fields = '__all__' #include all fields from the model