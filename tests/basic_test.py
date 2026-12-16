import pytest
from pydantic import ValidationError

from clonk.models.internal_job_spec import InternalJobSpec
from clonk.models.job_spec import job_spec_adapter


def test_job_spec() -> None:
    with pytest.raises(ValidationError):
        job_spec_adapter.validate_json('{"bad": 1}')


def test_job_spec_wrong_job_type() -> None:
    with pytest.raises(ValidationError):
        job_spec_adapter.validate_json('{"job_type": JobType.ULTRA}')


def test_job_spec_wrong_extra_field() -> None:
    with pytest.raises(ValidationError):
        job_spec_adapter.validate_json('{"done": True')


def test_job_spec_wrong_priority() -> None:
    with pytest.raises(ValidationError):
        job_spec_adapter.validate_json('{"priority": "high"')


def test_job_roundtrip() -> None:
    job = job_spec_adapter.validate_json(
        '{"job_name": "Job", "priority":3, "job_type": "generation", "prompt": "Hey", "context": "You are an AI model"}'
    )

    dumped = job.model_dump_json()

    job2 = job_spec_adapter.validate_json(dumped)

    assert job == job2


def test_internal_jobs_same_spec_different_id() -> None:
    job = job_spec_adapter.validate_json(
        '{"job_name": "Job", "priority":3, "job_type": "generation", "prompt": "Hey", "context": "You are an AI model"}'
    )

    internal_1 = InternalJobSpec.from_spec(job)
    internal_2 = InternalJobSpec.from_spec(job)

    assert internal_1.job_id != internal_2.job_id


def test_internal_job_roundtrip() -> None:
    job = job_spec_adapter.validate_json(
        '{"job_name": "Job", "priority":3, "job_type": "generation", "prompt": "Hey", "context": "You are an AI model"}'
    )

    internal_job: InternalJobSpec = InternalJobSpec.from_spec(job)

    dump = internal_job.model_dump_json()

    internal_job2 = InternalJobSpec.model_validate_json(dump)

    assert internal_job == internal_job2


def test_retry_does_not_change_id() -> None:

    job = job_spec_adapter.validate_json(
        '{"job_name": "Job", "priority":3, "job_type": "generation", "prompt": "Hey", "context": "You are an AI model"}'
    )

    internal_job: InternalJobSpec = InternalJobSpec.from_spec(job)

    internal_job.increase_retry_count(2)

    assert internal_job.retries == 2
