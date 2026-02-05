from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet, LevelViewSet, AssessmentViewSet, LessonViewSet,
    LessonContentViewSet, LanguageViewSet,
    ExerciseViewSet, ExerciseOptionViewSet, UserProgressViewSet, OfflineContentViewSet
)

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'levels', LevelViewSet)
router.register(r'assessments', AssessmentViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'lesson-contents', LessonContentViewSet)
router.register(r'languages', LanguageViewSet)
router.register(r'exercises', ExerciseViewSet)
router.register(r'exercise-options', ExerciseOptionViewSet)
router.register(r'user-progress', UserProgressViewSet)
router.register(r'offline-content', OfflineContentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]