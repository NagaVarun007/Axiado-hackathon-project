import numpy as np
import time
from datetime import datetime

def extract_features(telemetry, network_events):
    """
    Extract features from telemetry and network events.
    
    Args:
        telemetry: dict with keys 'cpu_temp', 'flash_write'
        network_events: list of {"time":..., "type":...} dicts
    
    Returns:
        numpy array of features [temp_norm, flash_write, beacon_flag]
    """
    # Extract telemetry values
    temp = telemetry.get("cpu_temp", 0)
    flash_write = telemetry.get("flash_write", 0)
    
    # Check for beacon events in last 30 seconds
    now = time.time()
    beacon_flag = 0
    
    for event in network_events:
        try:
            # Convert ISO timestamp to unix timestamp
            event_time = datetime.fromisoformat(event["time"]).timestamp()
            if event["type"] == "beacon" and (now - event_time) < 30:
                beacon_flag = 1
                break
        except (ValueError, KeyError):
            continue  # Skip malformed events
    
    # Normalize temperature (0-1 scale)
    temp_norm = temp / 100.0  # Assuming max temp around 100°C
    
    # Return as numpy array for ML compatibility
    features = np.array([temp_norm, flash_write, beacon_flag], dtype=float).reshape(1, -1)
    return features

if __name__ == "__main__":
    # Example usage
    import random
    from datetime import datetime
    
    telemetry = {"cpu_temp": random.uniform(30, 40), "flash_write": 0}
    now = datetime.now().isoformat()
    network_events = [
        {"time": now, "type": "normal"},
        {"time": now, "type": "beacon"}
    ]
    
    features = extract_features(telemetry, network_events)
    print(f"Features: {features.flatten()}") 