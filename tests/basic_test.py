import pytest
from pydantic import ValidationError

from clonk.models.job_spec import JobSpec


def test_job_spec() -> None:
    with pytest.raises(ValidationError):
        JobSpec.model_validate_json('{"bad": 1}')
