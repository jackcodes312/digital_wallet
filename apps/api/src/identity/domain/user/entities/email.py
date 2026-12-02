
from dataclasses import dataclass
from value_objects import EmailAddress


@dataclass
class Email:


    address: EmailAddress
    is_verified: bool = False
    if_primary: bool = False

    def change_email(self, new_address: EmailAddress) -> None:
        if new_address != self.address:
            self.address = new_address
            self.is_verified = False


    def verify(self) -> None:
        self.is_verified = True

    
