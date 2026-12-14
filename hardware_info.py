
import subprocess
import json


def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()

    except FileNotFoundError:
        return "Required command is not installed"

    except subprocess.CalledProcessError:
        return "Unable to collect information"


hardware_info = {
    "cpu": run_command(["lscpu"]),
    "ram": run_command(["free", "-h"]),
    "storage": run_command(["lsblk"]),
    "gpu": run_command(["lspci"])
}

print(json.dumps(hardware_info, indent=4))
