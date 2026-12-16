from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, TypeAdapter

from .priority import Priority


class BaseJobSpec(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    job_name: str
    priority: Priority

    description: str = ""


class TrainingJobSpec(BaseJobSpec):
    job_type: Literal["training"]

    dataset: str


class GenerationJobSpec(BaseJobSpec):
    job_type: Literal["generation"]

    prompt: str
    context: str


AnyJobSpec = TrainingJobSpec | GenerationJobSpec

JobSpec = Annotated[AnyJobSpec, Field(discriminator="job_type")]
job_spec_adapter: TypeAdapter[AnyJobSpec] = TypeAdapter(JobSpec)
