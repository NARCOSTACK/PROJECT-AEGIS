
from pathlib import Path
from datetime import datetime
import json
import time

# AEGIS - Controlled Ransomware Behaviour Simulator
# Incident: FCI-INC-001
# SAFETY: Only operates on the five listed working copies.

BASE_DIR = Path(r"C:\AEGIS\Incident-01\Simulation\Experiment-02\Working_Files")
LOG_FILE = Path(r"C:\AEGIS\Incident-01\Simulation\Experiment-02\AEGIS_Experiment2_Log.jsonl")
TARGETS = [
    BASE_DIR / "Finance" / "Q4_Financial_Report.txt.txt",
    BASE_DIR / "Human_Resources" / "Employee_Records.txt.txt",
    BASE_DIR / "Operations" / "Production_Inventory_Report.txt.txt",
    BASE_DIR / "Legal" / "Vendor_Service_Agreement.txt.txt",
    BASE_DIR / "Management" / "Internal_Management_Memo.txt.txt",
]

SIMULATION_MARKER = (
    "\n\n[AEGIS SIMULATION MARKER]\n"
    "This file was modified during controlled incident "
    "simulation FCI-INC-001.\n"
)


def record(action, file_path, details=""):
    event = {
        "timestamp": datetime.now().astimezone().isoformat(),
        "incident_id": "FCI-INC-001",
        "action": action,
        "file": str(file_path),
        "details": details,
    }

    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write(json.dumps(event) + "\n")

    print(f"[{event['timestamp']}] {action}: {file_path}")


def main():
    print("AEGIS CONTROLLED SIMULATION")
    print("No real encryption or destructive actions.")
    print()

    if not BASE_DIR.is_dir():
        raise SystemExit(f"Working directory not found: {BASE_DIR}")

    missing = [str(path) for path in TARGETS if not path.is_file()]

    if missing:
        raise SystemExit(
            "Safety check failed. Missing target files:\n"
            + "\n".join(missing)
        )

    print("All five target files verified.")
    print("Starting controlled simulation...\n")

    for path in TARGETS:
        # Read the working copy.
        original_content = path.read_text(encoding="utf-8")
        record("FILE_READ", path, f"Characters read: {len(original_content)}")

        time.sleep(1)

        # Append a harmless simulation marker.
        with path.open("a", encoding="utf-8") as file:
            file.write(SIMULATION_MARKER)

        record("FILE_MODIFIED", path, "Harmless marker appended")

        time.sleep(1)

        # Rename the working copy to a simulation-only extension.
        renamed_path = path.with_name(path.name + ".locked-simulated")
        path.rename(renamed_path)

        record(
            "FILE_RENAMED",
            renamed_path,
            f"Original name: {path.name}"
        )

        time.sleep(1)

    # Create a fictional ransom note in the simulation directory.
    note = BASE_DIR / "AEGIS_SIMULATION_NOTE.txt"

    note.write_text(
        "FORGECORE INDUSTRIES - SIMULATION NOTICE\n"
        "Incident: FCI-INC-001\n\n"
        "This is a fictional ransom note generated for a "
        "controlled DFIR exercise.\n"
        "No real encryption has occurred.\n",
        encoding="utf-8",
    )

    record("SIMULATION_NOTE_CREATED", note)

    print("\nSimulation completed.")
    print(f"Activity log: {LOG_FILE}")


if __name__ == "__main__":
    main()
