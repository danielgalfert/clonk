import uuid
from datetime import UTC, datetime
from typing import Self

from pydantic import BaseModel, ConfigDict, Field

from .job_spec import JobSpec


class InternalJobSpec(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=False, validate_assignment=True)
    # Server side additions
    job_id: uuid.UUID = Field(default_factory=uuid.uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    retries: int = Field(ge=0, default=0)
    output: str = Field(default="", max_length=10000)
    version: str = "1.0"

    job: JobSpec

    def increase_retry_count(self, retries: int = 1) -> None:
        if retries > 0:
            self.retries += retries

    @classmethod
    def from_spec(cls, spec: JobSpec) -> Self:
        return cls(job=spec)
