

from dataclasses import dataclass
from .entities import Email
from . import errors
from uuid import UUID

MAX_EMAILS = 3

@dataclass
class User:
    id: UUID
    emails: list[Email] = []
    username: str
    

    def add_email(self, email: Email) -> None:
        if len(self.emails) >= MAX_EMAILS:
            

    def change_email(self, email_id: str, email: Email) -> None:
        self.email = email


    def change_username(self, username: str) -> None:
        self.username = username


