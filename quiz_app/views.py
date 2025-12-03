from django.shortcuts import render,get_object_or_404
from rest_framework.decorators import api_view
from .models import QuestionItems
from .serializer import QuizSerializer
from rest_framework.response import Response

#1. List all questions
@api_view(['GET'])
def quest_list(request):
    questions = QuestionItems.objects.all()
    serializer = QuizSerializer(questions,many=True)
    return Response(serializer.data)

#2. Add questions
@api_view(['POST'])
def add_quest(request):
    is_many = isinstance(request.data,list)
    serializer = QuizSerializer(data=request.data,many=is_many)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

#3. Update questions
@api_view(['PUT'])
def update_quest(request,id):
    question = get_object_or_404(QuestionItems,id=id)
    serializer = QuizSerializer(question,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"Question updated succesfully!!"})
    return Response(serializer.errors)

#4. Delete questions
@api_view(['DELETE'])
def delete_quest(request,id):
    question = get_object_or_404(QuestionItems,id=id)
    question.delete()
    return Response({"message":"Question deleted succesfully!!"})

#5. Search questions
@api_view(['GET'])
def search_quest(request, id):
    question = get_object_or_404(QuestionItems, id=id)
    serializer = QuizSerializer(question)
    return Response(serializer.data)