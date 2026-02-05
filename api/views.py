from rest_framework.viewsets import ModelViewSet
from users.models import User
from level.models import Level
from assessment.models import Assessment
from lesson.models import Lesson
from lesson_content.models import LessonContent
from language.models import Language
from exercise.models import Exercise
from exercise_option.models import ExerciseOption
from user_progress.models import UserProgress
from offline_content.models import OfflineContent

from .serializers import (
    UserSerializer, LevelSerializer, AssessmentSerializer, LessonSerializer,
    LessonContentSerializer, LanguageSerializer, ExerciseSerializer,
    ExerciseOptionSerializer, UserProgressSerializer, OfflineContentSerializer,
)

class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class LevelViewSet(ModelViewSet):
    queryset = Level.objects.all()
    serializer_class = LevelSerializer

class AssessmentViewSet(ModelViewSet):
    queryset = Assessment.objects.all()
    serializer_class = AssessmentSerializer

class LessonViewSet(ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

class LessonContentViewSet(ModelViewSet):
    queryset = LessonContent.objects.all()
    serializer_class = LessonContentSerializer

class LanguageViewSet(ModelViewSet):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer

class ExerciseViewSet(ModelViewSet):
    queryset = Exercise.objects.all()
    serializer_class = ExerciseSerializer

class ExerciseOptionViewSet(ModelViewSet):
    queryset = ExerciseOption.objects.all()
    serializer_class = ExerciseOptionSerializer

class UserProgressViewSet(ModelViewSet):
    queryset = UserProgress.objects.all()
    serializer_class = UserProgressSerializer

class OfflineContentViewSet(ModelViewSet):
    queryset = OfflineContent.objects.all()
    serializer_class = OfflineContentSerializer