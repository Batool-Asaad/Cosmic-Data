from pydantic import BaseModel
from datetime import datetime
from pydantic import Field
from pydantic import ValidationError


class space_station(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str = Field(default=None, max_length=200)


def main() -> None:
    print("\nSpace Station Data Validation")

    try:
        print("========================================")
        d = datetime.now()
        station = space_station(station_id="ISS001",
                                name="International Space Station",
                                crew_size=6, power_level=85.5,
                                oxygen_level=92.3,
                                last_maintenance=d)

        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        if station.is_operational:
            print("Status: Operational")
        else:
            print("Status: Not operational")
        print()

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])

    try:
        print("========================================")
        d = datetime.now()
        station = space_station(station_id="ISS001",
                                name="International Space Station",
                                crew_size=37, power_level=85.5,
                                oxygen_level=92.3,
                                last_maintenance=d)

        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        if station.is_operational:
            print("Status: Operational")
        else:
            print("Status: Not operational")
        print()

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
