from pydantic import BaseModel, Field, ValidationError
from typing import Optional
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")

    print("========================================")
    print("Valid station created:")
    valid = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime(2025, 3, 1)
    )
    print(f"ID: {valid.station_id}")
    print(f"Name: {valid.name}")
    print(f"Crew: {valid.crew_size} people")
    print(f"Power: {valid.power_level}%")
    print(f"Oxygen: {valid.oxygen_level}%")
    if valid.is_operational:
        print("Status: Operational")
    else:
        print("Status: Not Operational")
    print("\n========================================")

    print("Expected validation error:")
    try:
        valid = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=25,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2025, 3, 1)
        )
    except ValidationError as err:
        print(err.errors()[0]['msg'])


if __name__ == "__main__":
    main()
