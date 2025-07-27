import random
import time
from datetime import datetime

network_log = []

def get_latest_telemetry():
    """Return the latest telemetry data as a dict."""
    temp = random.uniform(30, 40)  # normal CPU temp
    flash_write = 0  # normal - set to 1 to simulate attack
    return {"cpu_temp": temp, "flash_write": flash_write}

def get_latest_network_events():
    """Return the latest network events as a list."""
    return network_log.copy()

def simulate_network_event():
    """Simulate a new network event and add to log."""
    now = datetime.now().isoformat()
    event_type = random.choices(['normal', 'beacon'], weights=[0.8, 0.2])[0]
    network_log.append({'time': now, 'type': event_type})
    return event_type

if __name__ == "__main__":
    # Demo mode - print data every 5 seconds
    while True:
        telemetry = get_latest_telemetry()
        event_type = simulate_network_event()
        
        print(f"CPU Temp: {telemetry['cpu_temp']:.2f} °C, Flash Write: {telemetry['flash_write']}, Network Event: {event_type}")
        time.sleep(5) 