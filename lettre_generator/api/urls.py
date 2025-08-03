from django.urls import path
from .views import GenerateLetterView

urlpatterns = [
    path('generate-letter/', GenerateLetterView.as_view(), name='generate_letter'),
]