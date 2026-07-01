from unittest.mock import patch

from django.test import TestCase

from tutoring.models import (
    AdaptiveExerciseGenerationJob,
    AdaptiveExerciseGenerationJobStatus,
)
from tutoring.services.adaptive_exercise_job_service import (
    AdaptiveExerciseGenerationJobService,
)
from tutoring.services.adaptive_exercise_service import StudentNotFoundError


class AdaptiveExerciseGenerationJobServiceTests(TestCase):
    @patch("tutoring.services.adaptive_exercise_job_service._executor")
    def test_create_job_submits_background_work(self, executor):
        job = AdaptiveExerciseGenerationJobService().create_job(
            student_id="student-1",
            subject_id=2,
            topic_id=1102,
            count=2,
        )

        self.assertEqual(job.student_id, "student-1")
        self.assertEqual(job.count, 2)
        executor.submit.assert_called_once()

    def test_get_job_returns_existing_job(self):
        job = AdaptiveExerciseGenerationJob.objects.create(
            student_id="student-1",
            subject_id=2,
            topic_id=1102,
            count=1,
        )

        found_job = AdaptiveExerciseGenerationJobService().get_job(job.id)

        self.assertEqual(found_job, job)

    @patch("tutoring.services.adaptive_exercise_job_service.AdaptiveExerciseService")
    def test_run_job_marks_done_when_generation_succeeds(self, service_class):
        exercises = [{"exerciseId": "ai-1"}]
        service_class.return_value.generate_exercises.return_value = exercises
        job = AdaptiveExerciseGenerationJob.objects.create(
            student_id="student-1",
            subject_id=2,
            topic_id=1102,
            count=1,
        )

        AdaptiveExerciseGenerationJobService()._run_job(str(job.id))

        job.refresh_from_db()
        self.assertEqual(
            job.status,
            AdaptiveExerciseGenerationJobStatus.DONE,
        )
        self.assertEqual(job.result, {"exercises": exercises})
        self.assertEqual(job.error, "")

    @patch("tutoring.services.adaptive_exercise_job_service.AdaptiveExerciseService")
    def test_run_job_marks_failed_when_student_does_not_exist(
        self,
        service_class,
    ):
        job = AdaptiveExerciseGenerationJob.objects.create(
            student_id="missing-student",
            subject_id=2,
            topic_id=1102,
            count=1,
        )
        service_class.return_value.generate_exercises.side_effect = (
            StudentNotFoundError()
        )

        AdaptiveExerciseGenerationJobService()._run_job(str(job.id))

        job.refresh_from_db()
        self.assertEqual(
            job.status,
            AdaptiveExerciseGenerationJobStatus.FAILED,
        )
        self.assertEqual(job.error, "Studentul nu există.")
        self.assertIsNone(job.result)
        service_class.return_value.generate_exercises.assert_called_once_with(
            student_id="missing-student",
            subject_id=2,
            topic_id=1102,
            count=1,
        )

    @patch("tutoring.services.adaptive_exercise_job_service.AdaptiveExerciseService")
    def test_run_job_marks_failed_when_unexpected_error_occurs(self, service_class):
        service_class.return_value.generate_exercises.side_effect = RuntimeError("boom")
        job = AdaptiveExerciseGenerationJob.objects.create(
            student_id="student-1",
            subject_id=2,
            topic_id=1102,
            count=1,
        )

        AdaptiveExerciseGenerationJobService()._run_job(str(job.id))

        job.refresh_from_db()
        self.assertEqual(
            job.status,
            AdaptiveExerciseGenerationJobStatus.FAILED,
        )
        self.assertEqual(
            job.error,
            "Serviciul de exerciții adaptive nu este disponibil.",
        )
