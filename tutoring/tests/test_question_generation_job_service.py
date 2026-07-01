from unittest.mock import patch

from django.test import TestCase

from tutoring.models import QuestionGenerationJob, QuestionGenerationJobStatus
from tutoring.services.llm_question_generation_service import (
    LLMQuestionGenerationInvalidResponseError,
)
from tutoring.services.question_generation_job_service import (
    QuestionGenerationJobService,
)


class QuestionGenerationJobServiceTests(TestCase):
    @patch("tutoring.services.question_generation_job_service._executor")
    def test_create_job_submits_background_work(self, executor):
        job = QuestionGenerationJobService().create_job(
            content="lesson",
            count=2,
        )

        self.assertEqual(job.content, "lesson")
        self.assertEqual(job.count, 2)
        executor.submit.assert_called_once()

    def test_get_job_returns_existing_job(self):
        job = QuestionGenerationJob.objects.create(content="lesson", count=1)

        found_job = QuestionGenerationJobService().get_job(job.id)

        self.assertEqual(found_job, job)

    @patch("tutoring.services.question_generation_job_service.LLMQuestionGenerationService")
    def test_run_job_marks_done_when_generation_succeeds(self, service_class):
        questions = [{"text": "Question?"}]
        service_class.return_value.generate.return_value = questions
        job = QuestionGenerationJob.objects.create(content="lesson", count=1)

        QuestionGenerationJobService()._run_job(str(job.id))

        job.refresh_from_db()
        self.assertEqual(job.status, QuestionGenerationJobStatus.DONE)
        self.assertEqual(job.result, {"questions": questions})
        self.assertEqual(job.error, "")
        service_class.return_value.generate.assert_called_once_with(
            content="lesson",
            count=1,
        )

    @patch("tutoring.services.question_generation_job_service.LLMQuestionGenerationService")
    def test_run_job_marks_failed_when_generation_error_occurs(self, service_class):
        service_class.return_value.generate.side_effect = (
            LLMQuestionGenerationInvalidResponseError("bad response")
        )
        job = QuestionGenerationJob.objects.create(content="lesson", count=1)

        QuestionGenerationJobService()._run_job(str(job.id))

        job.refresh_from_db()
        self.assertEqual(job.status, QuestionGenerationJobStatus.FAILED)
        self.assertEqual(job.error, "bad response")

    @patch("tutoring.services.question_generation_job_service.LLMQuestionGenerationService")
    def test_run_job_marks_failed_when_unexpected_error_occurs(self, service_class):
        service_class.return_value.generate.side_effect = RuntimeError("boom")
        job = QuestionGenerationJob.objects.create(content="lesson", count=1)

        QuestionGenerationJobService()._run_job(str(job.id))

        job.refresh_from_db()
        self.assertEqual(job.status, QuestionGenerationJobStatus.FAILED)
        self.assertEqual(job.error, "Unexpected generation error.")
