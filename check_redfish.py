import requests
import urllib3

# Disable SSL warnings
urllib3.disable_warnings()

BMC = "https://localhost:2443"
AUTH = ("root", "0penBmc")

try:
    # 1) Get the ServiceRoot to prove connectivity
    root = requests.get(f"{BMC}/redfish/v1", auth=AUTH, verify=False)
    print("ServiceRoot OK:", root.status_code)
    
    # 2) Discover the Systems collection
    systems = requests.get(f"{BMC}/redfish/v1/Systems", auth=AUTH, verify=False).json()
    print("Systems:", systems["Members"])
    
    # 3) Grab the first system's URI
    system_uri = systems["Members"][0]["@odata.id"]
    print("Using System URI:", system_uri)
    
    # 4) Get system details
    system_info = requests.get(f"{BMC}{system_uri}", auth=AUTH, verify=False).json()
    print("System PowerState:", system_info.get("PowerState", "Unknown"))
    
except requests.exceptions.RequestException as e:
    print('Failed to connect to Redfish API:')
    print(e) 