from pydantic import BaseModel, Field, model_validator
from enum import Enum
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
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def mission_validation(self):
        if self.mission_id[0] != "M":
            raise Exception('Mission ID must start with "M"')
        ranks = [member.rank for member in self.crew]
        if Rank.captain not in ranks and Rank.commander not in ranks:
            raise Exception("Mission must have at least one "
                            "Commander or Captain")
        if self.duration_days > 365:
            experience = [member.years_experience for member in self.crew]
            five_years = [exp for exp in experience if exp >= 5]
            if len(five_years) < len(self.crew) / 2:
                raise Exception("Long missions (> 365 days) need "
                                "50% experienced crew (5+ years)")
        active = [member.is_active for member in self.crew]
        if False in active:
            raise Exception("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    crew_members = [
        CrewMember(
            member_id="C001",
            name="Sarah Conner",
            rank=Rank.commander,
            age=40,
            specialization="Mission Command",
            years_experience=20,
            is_active=True
        ),
        CrewMember(
            member_id="C002",
            name="John Smith",
            rank=Rank.lieutenant,
            age=33,
            specialization="Navigation",
            years_experience=10,
            is_active=True
        ),
        CrewMember(
            member_id="C003",
            name="Alice Johnson",
            rank=Rank.officer,
            age=23,
            specialization="Engineering",
            years_experience=5,
            is_active=True
        )
    ]
    valid = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime.now(),
        duration_days=900,
        crew=crew_members,
        budget_millions=2500.0
    )
    print(f"Mission: {valid.mission_name}")
    print(f"ID: {valid.mission_id}")
    print(f"Destination: {valid.destination}")
    print(f"Duration: {valid.duration_days} days")
    print(f"Budget: ${valid.budget_millions}M")
    print(f"Crew size: {len(valid.crew)}")
    print("Crew members:")
    for member in valid.crew:
        print(f"- {member.name} ({member.rank.value}) "
              f"- {member.specialization}")

    print("\n=========================================")
    print("Expected validation error:")
    crew_members = [
        CrewMember(
            member_id="C001",
            name="Sarah Conner",
            rank=Rank.cadet,
            age=40,
            specialization="Mission Command",
            years_experience=20,
            is_active=True
        ),
        CrewMember(
            member_id="C002",
            name="John Smith",
            rank=Rank.lieutenant,
            age=33,
            specialization="Navigation",
            years_experience=10,
            is_active=True
        ),
        CrewMember(
            member_id="C003",
            name="Alice Johnson",
            rank=Rank.officer,
            age=23,
            specialization="Engineering",
            years_experience=5,
            is_active=True
        )
    ]
    try:
        valid = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=crew_members,
            budget_millions=2500.0
        )
    except Exception as err:
        print(err)


if __name__ == "__main__":
    main()
