
import subprocess
import json


# Run Linux commands safely
def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )
        return result.stdout

    except (FileNotFoundError, subprocess.SubprocessError):
        return ""


# Collect CPU information
def get_cpu_info():
    output = run_command(["lscpu"])
    cpu = {}

    for line in output.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            cpu[key.strip()] = value.strip()

    return {
        "processor": cpu.get("Model name", "Unknown"),
        "architecture": cpu.get("Architecture", "Unknown"),
        "cores": cpu.get("Core(s) per socket", "Unknown"),
        "threads": cpu.get("CPU(s)", "Unknown")
    }


# Collect RAM information
def get_ram_info():
    output = run_command(["free", "-b"])
    lines = output.splitlines()

    if len(lines) < 2:
        return {"status": "Unavailable"}

    values = lines[1].split()

    return {
        "total_bytes": int(values[1]),
        "used_bytes": int(values[2]),
        "available_bytes": int(values[6])
    }


# Collect storage information
def get_storage_info():
    output = run_command(
        ["lsblk", "-b", "-J", "-o", "NAME,SIZE,TYPE"]
    )

    if not output:
        return {"status": "Unavailable"}

    try:
        data = json.loads(output)
        storage = []

        for device in data.get("blockdevices", []):
            if device.get("type") == "disk":
                storage.append({
                    "name": device.get("name"),
                    "size_bytes": device.get("size")
                })

        return storage

    except json.JSONDecodeError:
        return {"status": "Unable to parse storage information"}


# Collect GPU information
def get_gpu_info():
    output = run_command(["lspci"])

    gpu_list = []

    for line in output.splitlines():
        if (
            "VGA" in line
            or "3D controller" in line
            or "Display controller" in line
        ):
            gpu_list.append(line)

    if not gpu_list:
        return ["GPU information unavailable"]

    return gpu_list


# Collect all hardware information
hardware_data = {
    "cpu": get_cpu_info(),
    "ram": get_ram_info(),
    "storage": get_storage_info(),
    "gpu": get_gpu_info()
}


# Display hardware information in JSON format
print(json.dumps(hardware_data, indent=4))
