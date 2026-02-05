from rest_framework import serializers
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

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

class LevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Level
        fields = '__all__'

class AssessmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assessment
        fields = '__all__'

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'

class LessonContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonContent
        fields = '__all__'

class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = '__all__'

class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = '__all__'

class ExerciseOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExerciseOption
        fields = '__all__'

class UserProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProgress
        fields = '__all__'

class OfflineContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = OfflineContent
        fields = '__all__'