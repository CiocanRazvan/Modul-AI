
from django.conf import settings

from tutoring.models import Question, StudentProfile
from tutoring.services.recommendation_engine import QuestionRecommendationEngine
from tutoring.services.question_serialization_service import QuestionSerializationService
from tutoring.services.llm_fallback_question_service import LLMFallbackQuestionService


class StudentNotFoundError(Exception):
    pass


class AdaptiveExerciseService:
    def __init__(self):
        self.engine = QuestionRecommendationEngine()
        self.serializer = QuestionSerializationService()
        self.fallback_service = LLMFallbackQuestionService()

    def generate_exercises(
        self,
        student_id: str,
        subject_id: int,
        topic_id: int,
        count: int = 5,
    ) -> list[dict]:
        self._validate_student_exists(student_id)

        generated_question_ids = set()
        exercises = []

        max_attempts = count * 3
        attempts = 0

        while len(exercises) < count and attempts < max_attempts:
            attempts += 1

            recommendation = self._recommend_question(
                student_id=student_id,
                subject_id=subject_id,
                topic_id=topic_id,
                generated_question_ids=generated_question_ids,
            )

            if recommendation is None:
                self._append_fallback_exercises(
                    student_id=student_id,
                    subject_id=subject_id,
                    topic_id=topic_id,
                    generated_question_ids=generated_question_ids,
                    exercises=exercises,
                    count=count,
                )
                break

            if recommendation.question_id in generated_question_ids:
                break

            self._append_recommended_exercise(
                recommendation=recommendation,
                generated_question_ids=generated_question_ids,
                exercises=exercises,
            )

        return exercises

    def _recommend_question(
        self,
        student_id: str,
        subject_id: int,
        topic_id: int,
        generated_question_ids,
    ):
        return self.engine.recommend(
            user_id=student_id,
            subject_id=subject_id,
            topic_id=topic_id,
            excluded_question_ids=generated_question_ids,
        )

    def _append_recommended_exercise(
        self,
        recommendation,
        generated_question_ids,
        exercises: list[dict],
    ) -> None:
        generated_question_ids.add(recommendation.question_id)
        question = Question.objects.get(id=recommendation.question_id)

        exercises.append(self._serialize_question(question))

    def _append_fallback_exercises(
        self,
        student_id: str,
        subject_id: int,
        topic_id: int,
        generated_question_ids,
        exercises: list[dict],
        count: int,
    ) -> None:
        remaining_count = count - len(exercises)
        fallback_questions = self._generate_fallback_questions(
            student_id=student_id,
            subject_id=subject_id,
            topic_id=topic_id,
            excluded_question_ids=generated_question_ids,
            count=remaining_count,
        )

        for question in fallback_questions[:remaining_count]:
            generated_question_ids.add(question.id)
            exercises.append(self._serialize_question(question))

    def _generate_fallback_questions(
        self,
        student_id: str,
        subject_id: int,
        topic_id: int,
        excluded_question_ids,
        count: int,
    ):
        if not getattr(settings, "LLM_FALLBACK_ENABLED", True):
            return []

        if not hasattr(self.engine, "build_recommendation_context"):
            return []

        recommendation_context = self.engine.build_recommendation_context(
            user_id=student_id,
            subject_id=subject_id,
            topic_id=topic_id,
            excluded_question_ids=excluded_question_ids,
        )

        return self.fallback_service.generate_and_save_many(
            subject_id=subject_id,
            topic_id=topic_id,
            recommendation_context=recommendation_context,
            count=count,
        )

    def _validate_student_exists(self, student_id: str) -> None:
        exists = StudentProfile.objects.filter(
            student_id=student_id,
            is_active=True,
        ).exists()

        if not exists:
            raise StudentNotFoundError()

    def _build_exercise_id(self, question: Question) -> str:
        return f"ai-{question.id}"

    def _serialize_question(self, question: Question) -> dict:
        exercise_id = self._build_exercise_id(question)

        question.ml_exercise_id = exercise_id
        question.save(update_fields=["ml_exercise_id"])

        return self.serializer.serialize(
            question=question,
            exercise_id=exercise_id,
        )
