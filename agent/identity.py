from pathlib import Path
import uuid

# for production
# path_to_uuid = Path("/var/lib/sysm/agent_id") 


# for development
path_to_uuid = Path(__file__).resolve().parent / "data" / "agent_id"

def get_uuid():
    if path_to_uuid.is_file():
        value = path_to_uuid.read_text().strip()

        try:
            parsed_uuid = uuid.UUID(value)
            return str(parsed_uuid)
        except ValueError:
            raise ValueError(f"Invalid UUID: {value}") from None


    value = uuid.uuid4()

    path_to_uuid.parent.mkdir(parents=True, exist_ok=True)
    path_to_uuid.write_text(str(value))

    return str(value)


if __name__ == "__main__":
    print(get_uuid())