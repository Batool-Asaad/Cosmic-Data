from enum import Enum
from pydantic import BaseModel
from pydantic import model_validator
from pydantic import Field
from pydantic import ValidationError
from datetime import datetime


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class Contact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str = Field(default=None, max_length=500)
    is_verified: bool = Field(default=None)

    @model_validator(mode='after')
    def contact_check(self) -> "Contact":
        if self.contact_id[:2] != "AC":
            raise ValueError('Contact ID must start with "AC"')
        if self.contact_type == ContactType.physical:
            if not self.is_verified:
                raise ValueError("Physical contact reports must be verified")
        if self.contact_type.value == ContactType.telepathic.value:
            if self.witness_count < 3:
                e = "Telepathic contact requires at least 3 witnesses"
                raise ValueError(e)
        if self.signal_strength > 7.0:
            if not self.message_received:
                e = "Strong signals (> 7.0) should include received messages"
                raise ValueError(e)
        return self


def main() -> None:
    d = datetime.now()
    print("\nAlien Contact Log Validation")

    try:
        msg = "Greetings from Zeta Reticuli"
        contact = Contact(contact_id="AC_2024_001",
                          timestamp=d,
                          location="Area 51, Nevada",
                          contact_type="radio",
                          signal_strength=8.5,
                          duration_minutes=45,
                          witness_count=5,
                          message_received=msg)
        print("======================================")
        print("Valid contact report:")
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        if contact.message_received:
            print(f"Message: {contact.message_received}\n")

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])

    try:
        print("======================================")
        msg = "Greetings from Zeta Reticuli"
        contact = Contact(contact_id="AC_2024_001",
                          timestamp=d,
                          location="Area 51, Nevada",
                          contact_type="telepathic",
                          signal_strength=8.5,
                          duration_minutes=45,
                          witness_count=2,
                          message_received=msg)
        print("Valid contact report:")
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        if contact.message_received:
            print(f"Message: {contact.message_received}\n")

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
