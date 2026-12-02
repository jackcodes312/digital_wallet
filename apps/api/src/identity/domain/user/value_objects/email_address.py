
from dataclasses import dataclass


@dataclass(frozen=True)
class EmailAddress:
    value: str

    