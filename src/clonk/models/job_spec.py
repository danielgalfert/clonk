from typing import Any

from pydantic import BaseModel, ConfigDict

from .job_type import JobType
from .priority import Priority


class JobSpec(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    job_name: str
    priority: Priority
    job_type: JobType

    description: str = ""
    args: dict[str, Any] = {}
