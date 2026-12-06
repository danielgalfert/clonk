import uuid
from datetime import datetime
from typing import Self

from pydantic import ConfigDict, Field

from .job_spec import JobSpec


class InternalJobSpec(JobSpec):
    model_config = ConfigDict(frozen=False, validate_assignment=True)
    # Server side additions
    job_id: uuid.UUID = Field(default_factory=uuid.uuid4)
    created_at: datetime = Field(default_factory=datetime.now)

    retries: int = Field(ge=0, default=0)

    version: str = "1.0"

    def increase_retry_count(self, retries: int = 1) -> None:
        self.retries += retries

    @classmethod
    def from_spec(cls, spec: JobSpec) -> Self:
        return cls(**spec.model_dump())
