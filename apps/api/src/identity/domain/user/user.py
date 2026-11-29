

from dataclasses import dataclass
from uuid import UUID

@dataclass
class User:
    id: UUID
    email: str
    username: str
    



    def change_email(self, email: str) -> None:
        self.email = email


    def change_username(self, username: str) -> None:
        self.username = username


