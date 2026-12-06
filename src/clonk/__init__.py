from .models.job_spec import JobSpec
from .models.job_type import JobType
from .models.priority import Priority


def main() -> None:

    spec = JobSpec(
        job_name="test1",
        priority=Priority.HIGH,
        job_type=JobType.GENERIC,
        description="A simple job",
    )

    print(spec)


if __name__ == "__main__":
    main()
