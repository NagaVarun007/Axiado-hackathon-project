import hashlib
import os
import subprocess

# Path to firmware file inside the container
FW_PATH = "/usr/share/oem/firmware.bin"
CONTAINER_NAME = "hoyathali-openbmc-qemu-redfish-v1"  # Updated container name
HASH_PATH = "firmware.hash"

def compute_sha256(filepath):
    """Compute SHA-256 hash of a file."""
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            sha256.update(chunk)
    return sha256.hexdigest()

def compute_container_sha256(filepath):
    """Compute SHA-256 hash of a file inside the Docker container."""
    try:
        cmd = ["docker", "exec", CONTAINER_NAME, "sha256sum", filepath]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.split()[0]
    except subprocess.CalledProcessError as e:
        print(f"Error accessing container file {filepath}: {e}")
        return None
    except FileNotFoundError:
        print("Docker not found. Please ensure Docker is installed and running.")
        return None

def init_baseline():
    """Initialize the baseline firmware hash."""
    print(f"Computing baseline hash for {FW_PATH}...")
    baseline_hash = compute_container_sha256(FW_PATH)
    
    if baseline_hash:
        with open(HASH_PATH, 'w') as f:
            f.write(baseline_hash)
        print("Baseline hash saved:", baseline_hash)
        return True
    else:
        # Fallback to local file
        print("Container access failed. Using local firmware.bin...")
        if os.path.exists("firmware.bin"):
            baseline_hash = compute_sha256("firmware.bin")
            with open(HASH_PATH, 'w') as f:
                f.write(baseline_hash)
            print("Baseline hash saved (local):", baseline_hash)
            return True
        else:
            print("No firmware file found. Creating dummy file...")
            with open("firmware.bin", 'wb') as f:
                f.write(os.urandom(1024))
            baseline_hash = compute_sha256("firmware.bin")
            with open(HASH_PATH, 'w') as f:
                f.write(baseline_hash)
            print("Baseline hash saved (dummy):", baseline_hash)
            return True

def check_firmware_integrity():
    """Check if firmware has been tampered with."""
    if not os.path.exists(HASH_PATH):
        print("No baseline hash found. Running init_baseline()...")
        return init_baseline()
    
    # Try container first, fallback to local
    current_hash = compute_container_sha256(FW_PATH)
    if current_hash is None:
        print("Container access failed. Checking local firmware.bin...")
        if os.path.exists("firmware.bin"):
            current_hash = compute_sha256("firmware.bin")
        else:
            print("No local firmware file found.")
            return False
    
    with open(HASH_PATH, 'r') as f:
        baseline_hash = f.read().strip()
    
    if current_hash == baseline_hash:
        print("Firmware OK:", current_hash[:16] + "...")
        return True
    else:
        print("!!! Firmware TAMPERED!")
        print("Expected:", baseline_hash)
        print("Current:", current_hash)
        return False

if __name__ == "__main__":
    # Initialize baseline (run once)
    init_baseline()
    
    # Check firmware integrity
    check_firmware_integrity() 