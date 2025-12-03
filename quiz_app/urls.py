from django.urls import path
from .views import quest_list,add_quest,update_quest,delete_quest,search_quest

urlpatterns = [
    path('quiz/questions/',quest_list,),
    path('quiz/questions/add/',add_quest),
    path('quiz/questions/update/<int:id>/',update_quest),
    path('quiz/questions/delete/<int:id>/',delete_quest),
    path('quiz/questions/search/<int:id>/',search_quest),
]