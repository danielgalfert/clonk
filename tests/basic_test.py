import json
from typing import Any

import pytest
from pydantic import ValidationError

from clonk.models.internal_job_spec import InternalJobSpec
from clonk.models.job_spec import AnyJobSpec, job_spec_adapter


def valid_job_data() -> dict[str, Any]:
    """A complete, valid generation job. Tests copy it and break one thing."""
    return {
        "job_name": "Job",
        "priority": 3,
        "job_type": "generation",
        "prompt": "Hey",
        "context": "You are an AI model",
    }


def make_job() -> AnyJobSpec:
    return job_spec_adapter.validate_json(json.dumps(valid_job_data()))


def test_valid_job_is_accepted() -> None:
    job = make_job()

    assert job.job_name == "Job"


def test_missing_fields_are_rejected() -> None:
    with pytest.raises(ValidationError):
        job_spec_adapter.validate_json('{"bad": 1}')


@pytest.mark.parametrize(
    ("change", "error_type"),
    [
        ({"job_type": "ultra"}, "union_tag_invalid"),
        ({"done": True}, "extra_forbidden"),
        ({"priority": "high"}, "enum"),
    ],
    ids=["unknown_job_type", "extra_field", "string_priority"],
)
def test_invalid_job_is_rejected(change: dict[str, Any], error_type: str) -> None:
    data = valid_job_data() | change

    with pytest.raises(ValidationError) as exc_info:
        job_spec_adapter.validate_json(json.dumps(data))

    assert exc_info.value.errors()[0]["type"] == error_type


def test_job_roundtrip() -> None:
    job = make_job()

    job2 = job_spec_adapter.validate_json(job.model_dump_json())

    assert job == job2


def test_internal_jobs_same_spec_different_id() -> None:
    job = make_job()

    internal_1 = InternalJobSpec.from_spec(job)
    internal_2 = InternalJobSpec.from_spec(job)

    assert internal_1.job_id != internal_2.job_id


def test_internal_job_roundtrip() -> None:
    internal_job = InternalJobSpec.from_spec(make_job())

    internal_job2 = InternalJobSpec.model_validate_json(internal_job.model_dump_json())

    assert internal_job == internal_job2


def test_retry_does_not_change_id() -> None:
    internal_job = InternalJobSpec.from_spec(make_job())
    job_id = internal_job.job_id

    internal_job.increase_retry_count(2)

    assert internal_job.retries == 2
    assert internal_job.job_id == job_id


def test_negative_retries_are_rejected() -> None:
    internal_job = InternalJobSpec.from_spec(make_job())

    with pytest.raises(ValidationError):
        internal_job.retries = -1


def test_too_long_output_is_rejected() -> None:
    with pytest.raises(ValidationError):
        InternalJobSpec(job=make_job(), output="x" * 10_001)


def test_max_length_output_is_accepted() -> None:
    internal_job = InternalJobSpec(job=make_job(), output="x" * 10_000)

    assert len(internal_job.output) == 10_000
