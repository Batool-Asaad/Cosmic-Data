from enum import Enum
from pydantic import BaseModel
from pydantic import model_validator
from pydantic import Field
from pydantic import ValidationError
from datetime import datetime


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def mission_check(self) -> "SpaceMission":
        if self.mission_id[:1] != "M":
            raise ValueError("Mission ID must start with 'M'")

        is_captain_commander = False
        for member in self.crew:
            if member.rank.value == Rank.captain.value:
                is_captain_commander = True
            if member.rank.value == Rank.commander.value:
                is_captain_commander = True
        if not is_captain_commander:
            e = "Mission must have at least one Commander or Captain"
            raise ValueError(e)

        if self.duration_days > 365:
            total_experience = 0
            for member in self.crew:
                total_experience += member.years_experience
            if total_experience < 5:
                e = "Long missions need (5+ years) experienced crew"
                raise ValueError(e)

        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("\nSpace Mission Crew Validation")
    try:
        d = datetime.now()
        print("=========================================")
        members = [CrewMember(member_id="mem1",
                              name="Sarah Connor",
                              rank="commander",
                              age=54,
                              specialization="Mission Command",
                              years_experience=3),
                   CrewMember(member_id="mem2",
                              name="John Smith",
                              rank="lieutenant",
                              age=47,
                              specialization="Navigation",
                              years_experience=6),
                   CrewMember(member_id="mem3",
                              name="Alice Johnson",
                              rank="officer",
                              age=40,
                              specialization="Engineering",
                              years_experience=2)]

        mission = SpaceMission(mission_id="M2024_MARS",
                               mission_name="Mars Colony Establishment",
                               destination="Mars",
                               duration_days=900,
                               budget_millions=2500,
                               crew=members,
                               launch_date=d)
        print("Valid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for member in mission.crew:
            print(f"- {member.name} ({member.rank.value}) - ", end="")
            print(f"{member.specialization}")
        print()

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])

    try:
        d = datetime.now()
        print("=========================================")
        members = [CrewMember(member_id="mem1",
                              name="Sarah Connor",
                              rank="officer",
                              age=54,
                              specialization="Mission Command",
                              years_experience=3),
                   CrewMember(member_id="mem2",
                              name="John Smith",
                              rank="lieutenant",
                              age=47,
                              specialization="Navigation",
                              years_experience=6),
                   CrewMember(member_id="mem3",
                              name="Alice Johnson",
                              rank="officer",
                              age=40,
                              specialization="Engineering",
                              years_experience=2)]

        mission = SpaceMission(mission_id="M2024_MARS",
                               mission_name="Mars Colony Establishment",
                               destination="Mars",
                               duration_days=900,
                               budget_millions=2500,
                               crew=members,
                               launch_date=d)
        print("Valid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for member in mission.crew:
            print(f"- {member.name} ({member.rank.value}) - ", end="")
            print(f"{member.specialization}")
        print()

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
