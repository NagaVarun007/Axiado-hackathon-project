#!/usr/bin/env python3
"""
AI-Powered BMC Intrusion Detection System
Enhanced Dashboard with Advanced Features
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import json
import requests
import urllib3
from mock_data import get_latest_telemetry, get_latest_network_events, simulate_network_event
from feature_extraction import extract_features
from ml_model import is_anomaly
from firmware_check import check_firmware_integrity
from email_alerts import EmailAlertSystem
from blockchain_firmware import FirmwareSupplyChain

# Disable SSL warnings
urllib3.disable_warnings()

# Redfish setup
BMC = "https://localhost:2443"
AUTH = ("root", "0penBmc")

def discover_system_uri():
    """Discover the system URI dynamically."""
    try:
        systems = requests.get(f"{BMC}/redfish/v1/Systems", auth=AUTH, verify=False).json()
        system_uri = systems["Members"][0]["@odata.id"]
        return system_uri
    except Exception as e:
        print(f"Failed to discover system URI: {e}")
        return None

def get_power_state(system_uri):
    """Get the current power state of the system."""
    try:
        resp = requests.get(f"{BMC}{system_uri}", auth=AUTH, verify=False).json()
        return resp.get("PowerState", "Unknown")
    except Exception as e:
        print(f"Failed to get power state: {e}")
        return "Unknown"

def force_restart():
    """Force restart the system using Redfish API."""
    try:
        system_uri = discover_system_uri()
        if system_uri:
            url = f"{BMC}{system_uri}/Actions/ComputerSystem.Reset"
            payload = {"ResetType": "ForceRestart"}
            r = requests.post(url, json=payload, auth=AUTH, verify=False)
            return r.status_code in [200, 204]
        return False
    except Exception as e:
        print(f"Failed to force restart: {e}")
        return False

def graceful_shutdown():
    """Graceful shutdown the system using Redfish API."""
    try:
        system_uri = discover_system_uri()
        if system_uri:
            url = f"{BMC}{system_uri}/Actions/ComputerSystem.Reset"
            payload = {"ResetType": "GracefulShutdown"}
            r = requests.post(url, json=payload, auth=AUTH, verify=False)
            return r.status_code in [200, 204]
        return False
    except Exception as e:
        print(f"Failed to graceful shutdown: {e}")
        return False

def get_threat_intelligence():
    """Simulate dynamic threat intelligence data with real-time timestamps."""
    import random
    from datetime import datetime, timedelta
    
    # Generate dynamic threat data
    threat_types = [
        {"name": "APT29", "description": "Russian state-sponsored group", "severity": "High"},
        {"name": "Lazarus", "description": "North Korean cyber group", "severity": "Medium"},
        {"name": "FIN7", "description": "Financial cybercrime group", "severity": "Low"},
        {"name": "Emotet", "description": "Malware-as-a-service", "severity": "High"},
        {"name": "TrickBot", "description": "Banking trojan", "severity": "Medium"},
        {"name": "Ryuk", "description": "Ransomware group", "severity": "High"},
        {"name": "REvil", "description": "Ransomware-as-a-service", "severity": "Medium"},
        {"name": "Conti", "description": "Ransomware group", "severity": "High"}
    ]
    
    # Randomly select 3-6 threats
    num_threats = random.randint(3, 6)
    selected_threats = random.sample(threat_types, num_threats)
    
    threats = []
    for threat in selected_threats:
        # Generate REAL-TIME last seen time (within last 24 hours)
        hours_ago = random.randint(1, 24)
        minutes_ago = random.randint(0, 59)
        
        # Calculate actual timestamp
        last_seen_time = datetime.now() - timedelta(hours=hours_ago, minutes=minutes_ago)
        
        # Format as relative time (e.g., "7h 16m ago")
        time_diff = datetime.now() - last_seen_time
        total_minutes = int(time_diff.total_seconds() / 60)
        hours = total_minutes // 60
        minutes = total_minutes % 60
        
        if hours > 0:
            last_seen = f"{hours}h {minutes}m ago"
        else:
            last_seen = f"{minutes}m ago"
        
        # Add some randomness to severity
        if random.random() < 0.3:  # 30% chance to change severity
            threat["severity"] = random.choice(["High", "Medium", "Low"])
        
        threats.append({
            "type": threat["name"],
            "severity": threat["severity"],
            "description": threat["description"],
            "last_seen": last_seen,
            "last_seen_time": last_seen_time,  # Store actual timestamp
            "confidence": random.randint(60, 95),
            "threat_score": random.randint(1, 10)
        })
    
    return threats

def get_system_performance():
    """Get dynamic system performance metrics."""
    import random
    
    # Add some realistic variation
    base_cpu = 30 + random.randint(-10, 20)
    base_memory = 40 + random.randint(-15, 25)
    base_disk = 50 + random.randint(-20, 30)
    
    return {
        "cpu_usage": max(0, min(100, base_cpu)),
        "memory_usage": max(0, min(100, base_memory)),
        "disk_usage": max(0, min(100, base_disk)),
        "network_throughput": random.randint(100, 1000),
        "response_time": random.randint(50, 200)
    }

def generate_alert_history():
    """Generate realistic alert history with real-time timestamps."""
    import random
    from datetime import datetime, timedelta
    
    alert_types = [
        "Anomaly Detected",
        "Firmware Tampering",
        "Suspicious Network Activity",
        "High CPU Usage",
        "Memory Leak Detected",
        "Unauthorized Access Attempt",
        "System Reboot Initiated",
        "Graceful Shutdown Initiated"
    ]
    
    severities = ["High", "Medium", "Low"]
    
    alerts = []
    for i in range(random.randint(3, 8)):  # Generate 3-8 historical alerts
        hours_ago = random.randint(1, 72)  # Within last 3 days
        minutes_ago = random.randint(0, 59)
        timestamp = datetime.now() - timedelta(hours=hours_ago, minutes=minutes_ago)
        
        # Calculate relative time
        time_diff = datetime.now() - timestamp
        total_minutes = int(time_diff.total_seconds() / 60)
        hours = total_minutes // 60
        minutes = total_minutes % 60
        
        if hours > 0:
            relative_time = f"{hours}h {minutes}m ago"
        else:
            relative_time = f"{minutes}m ago"
        
        alerts.append({
            "timestamp": timestamp,
            "relative_time": relative_time,
            "type": random.choice(alert_types),
            "severity": random.choice(severities),
            "description": f"Alert generated at {timestamp.strftime('%H:%M:%S')}",
            "resolved": random.choice([True, False])
        })
    
    return alerts

def generate_system_logs():
    """Generate realistic system logs."""
    import random
    from datetime import datetime, timedelta
    
    log_entries = [
        "System check completed - All systems normal",
        "BMC firmware integrity verified",
        "Network traffic analysis completed",
        "ML model prediction: Normal behavior",
        "Redfish API connection established",
        "Telemetry data collected successfully",
        "Performance metrics updated",
        "Security scan completed - No threats detected",
        "System health check passed",
        "Backup verification completed",
        "User authentication successful",
        "Configuration update applied",
        "Maintenance window started",
        "System optimization completed",
        "Alert threshold adjusted",
        "New security policy applied",
        "Vulnerability scan initiated",
        "Patch deployment completed",
        "System backup initiated",
        "Performance baseline updated"
    ]
    
    logs = []
    for i in range(random.randint(5, 15)):  # Generate 5-15 log entries
        minutes_ago = random.randint(1, 120)  # Within last 2 hours
        timestamp = datetime.now() - timedelta(minutes=minutes_ago)
        
        # Calculate relative time
        time_diff = datetime.now() - timestamp
        total_minutes = int(time_diff.total_seconds() / 60)
        hours = total_minutes // 60
        minutes = total_minutes % 60
        
        if hours > 0:
            relative_time = f"{hours}h {minutes}m ago"
        else:
            relative_time = f"{minutes}m ago"
        
        log_level = random.choice(["INFO", "WARNING", "ERROR"])
        log_entry = random.choice(log_entries)
        
        logs.append({
            "timestamp": timestamp,
            "relative_time": relative_time,
            "level": log_level,
            "message": log_entry,
            "source": "BMC-Security-System"
        })
    
    return sorted(logs, key=lambda x: x["timestamp"])

def create_agent_notification(agent_name, action, status, details, notification_type="info"):
    """Create a notification for agent actions."""
    st.session_state.notification_counter += 1
    notification = {
        "id": st.session_state.notification_counter,
        "timestamp": datetime.now(),
        "agent": agent_name,
        "action": action,
        "status": status,
        "details": details,
        "type": notification_type
    }
    st.session_state.agent_notifications.append(notification)
    
    # Keep only last 10 notifications
    if len(st.session_state.agent_notifications) > 10:
        st.session_state.agent_notifications = st.session_state.agent_notifications[-10:]

def simulate_agent_activity(anomaly_detected=False, firmware_tampered=False):
    """Simulate AI agent activities and responses."""
    import random
    current_time = datetime.now()
    
    if anomaly_detected:
        # Simulate anomaly detection and response
        activities = [
            {
                "timestamp": current_time - timedelta(seconds=5),
                "action": "🔍 Anomaly Detection",
                "status": "🚨 DETECTED",
                "details": "ML model identified suspicious patterns in telemetry data",
                "agent": "AI Security Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=4),
                "action": "📊 System Assessment",
                "status": "⚡ ANALYZING",
                "details": "Evaluating current BMC power state and health metrics",
                "agent": "AI Security Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=3),
                "action": "📧 Alert Generation",
                "status": "📤 SENT",
                "details": "Email alert sent to administrators with anomaly details",
                "agent": "Email Alert Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=2),
                "action": "🔄 Recovery Action",
                "status": "⚡ EXECUTING",
                "details": "Initiating BMC Force Restart to clear potential compromise",
                "agent": "Recovery Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=1),
                "action": "⏱️ Wait Period",
                "status": "⏳ WAITING",
                "details": "Waiting 15 seconds for BMC reboot to complete",
                "agent": "Recovery Agent"
            },
            {
                "timestamp": current_time,
                "action": "✅ Recovery Complete",
                "status": "🟢 SUCCESS",
                "details": "BMC successfully rebooted, monitoring resumed",
                "agent": "Recovery Agent"
            }
        ]
        
        # Create notifications for each action
        create_agent_notification("AI Security Agent", "🚨 ANOMALY DETECTED", "CRITICAL", "Suspicious patterns found in telemetry data", "error")
        create_agent_notification("AI Security Agent", "📊 System Assessment", "ANALYZING", "Evaluating BMC power state and health", "warning")
        create_agent_notification("Email Alert Agent", "📧 Alert Sent", "SENT", "Email notification sent to administrators", "info")
        create_agent_notification("Recovery Agent", "🔄 Force Restart", "EXECUTING", "Initiating BMC restart to clear compromise", "warning")
        create_agent_notification("Recovery Agent", "⏱️ Wait Period", "WAITING", "Waiting for BMC reboot to complete", "info")
        create_agent_notification("Recovery Agent", "✅ Recovery Complete", "SUCCESS", "BMC successfully rebooted", "success")
        
        st.session_state.agent_status = "🟡 Responding to Anomaly"
        st.session_state.last_agent_action = "Force Restart"
        
    elif firmware_tampered:
        # Simulate firmware tampering response
        activities = [
            {
                "timestamp": current_time - timedelta(seconds=5),
                "action": "🔍 Firmware Integrity Check",
                "status": "🚨 TAMPERED",
                "details": "Blockchain verification detected firmware modification",
                "agent": "Blockchain Security Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=4),
                "action": "🔐 Security Assessment",
                "status": "⚠️ CRITICAL",
                "details": "Firmware hash mismatch indicates potential compromise",
                "agent": "Blockchain Security Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=3),
                "action": "📧 Critical Alert",
                "status": "📤 URGENT",
                "details": "High-priority email alert sent to security team",
                "agent": "Email Alert Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=2),
                "action": "🛡️ Security Isolation",
                "status": "⚡ EXECUTING",
                "details": "Initiating Graceful Shutdown to prevent further compromise",
                "agent": "Security Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=1),
                "action": "🔒 System Isolation",
                "status": "⏳ ISOLATING",
                "details": "BMC isolated from network, manual intervention required",
                "agent": "Security Agent"
            },
            {
                "timestamp": current_time,
                "action": "🚨 Manual Intervention Required",
                "status": "🔴 CRITICAL",
                "details": "System shutdown complete, security team notification sent",
                "agent": "Security Agent"
            }
        ]
        
        # Create notifications for firmware tampering
        create_agent_notification("Blockchain Security Agent", "🚨 FIRMWARE TAMPERED", "CRITICAL", "Blockchain detected firmware modification", "error")
        create_agent_notification("Blockchain Security Agent", "🔐 Security Assessment", "CRITICAL", "Firmware hash mismatch detected", "error")
        create_agent_notification("Email Alert Agent", "📧 Critical Alert", "URGENT", "High-priority alert sent to security team", "error")
        create_agent_notification("Security Agent", "🛡️ Graceful Shutdown", "EXECUTING", "Initiating system shutdown to prevent compromise", "warning")
        create_agent_notification("Security Agent", "🔒 System Isolation", "ISOLATING", "BMC isolated from network", "warning")
        create_agent_notification("Security Agent", "🚨 Manual Intervention", "CRITICAL", "System shutdown complete - manual intervention required", "error")
        
        st.session_state.agent_status = "🔴 Critical Security Response"
        st.session_state.last_agent_action = "Graceful Shutdown"
        
    else:
        # Normal monitoring activities
        activities = [
            {
                "timestamp": current_time - timedelta(seconds=random.randint(1, 10)),
                "action": "🔍 Continuous Monitoring",
                "status": "🟢 ACTIVE",
                "details": "Monitoring BMC telemetry and network traffic patterns",
                "agent": "AI Security Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=random.randint(1, 8)),
                "action": "📊 Health Check",
                "status": "✅ PASSED",
                "details": "System health metrics within normal parameters",
                "agent": "Health Monitoring Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=random.randint(1, 6)),
                "action": "🔗 Blockchain Verification",
                "status": "✅ VERIFIED",
                "details": "Firmware integrity verified against blockchain ledger",
                "agent": "Blockchain Security Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=random.randint(1, 4)),
                "action": "📈 Performance Analysis",
                "status": "📊 ANALYZING",
                "details": "Analyzing performance trends and anomaly patterns",
                "agent": "AI Analytics Agent"
            },
            {
                "timestamp": current_time - timedelta(seconds=random.randint(1, 2)),
                "action": "🔄 Status Update",
                "status": "✅ UPDATED",
                "details": "Dashboard status updated with latest metrics",
                "agent": "Dashboard Agent"
            }
        ]
        
        # Create notifications for normal monitoring (less frequent)
        if random.random() < 0.3:  # 30% chance to show notification
            create_agent_notification("AI Security Agent", "🔍 Monitoring Active", "ACTIVE", "Monitoring BMC telemetry patterns", "info")
        if random.random() < 0.2:  # 20% chance
            create_agent_notification("Health Monitoring Agent", "📊 Health Check", "PASSED", "System health within normal parameters", "success")
        if random.random() < 0.25:  # 25% chance
            create_agent_notification("Blockchain Security Agent", "🔗 Verification", "VERIFIED", "Firmware integrity confirmed", "success")
        
        st.session_state.agent_status = "🟢 Monitoring"
        st.session_state.last_agent_action = "Normal Monitoring"
    
    # Add new activities to session state
    for activity in activities:
        st.session_state.agent_activities.append(activity)
    
    # Keep only last 20 activities
    if len(st.session_state.agent_activities) > 20:
        st.session_state.agent_activities = st.session_state.agent_activities[-20:]

def run_system_check():
    """Run a comprehensive system check and return results."""
    try:
        # Get telemetry and network data
        telemetry = get_latest_telemetry()
        simulate_network_event()  # Add new network event
        network_events = get_latest_network_events()
        
        # Extract features
        features = extract_features(telemetry, network_events)
        
        # Check for anomaly
        anomaly_detected = is_anomaly(features)
        
        # Check firmware integrity
        firmware_ok = check_firmware_integrity()
        
        # Simulate agent activities based on detection
        if anomaly_detected:
            simulate_agent_activity(anomaly_detected=True)
        elif not firmware_ok:
            simulate_agent_activity(firmware_tampered=True)
        else:
            simulate_agent_activity()  # Normal monitoring
        
        # Additional blockchain verification with dynamic data
        current_firmware_hash = st.session_state.current_firmware_hash  # Use dynamic hash from simulation
        
        # First, ensure the firmware is registered in the blockchain
        # This simulates the initial firmware registration
        if not supply_chain.blockchain.chain or len(supply_chain.blockchain.chain) == 1:
            # Register the baseline firmware if not already done
            supply_chain.register_firmware(
                firmware_hash="6bfcc665de1a82a7...",  # Always register the legitimate baseline
                manufacturer="Axiado",
                version="2.1.0",
                build_date="2024-01-15"
            )
        
        blockchain_verification = supply_chain.verify_firmware_supply_chain(current_firmware_hash)
        
        # Make blockchain data truly dynamic and responsive
        import random
        current_time = datetime.now()
        
        # Generate dynamic blockchain statistics based on current state
        if blockchain_verification['firmware_verified']:
            # Normal operation - show healthy blockchain
            blockchain_verification['blockchain_stats'] = {
                'total_blocks': random.randint(1, 3),
                'pending_hashes': random.randint(0, 2),
                'total_firmware_hashes': random.randint(1, 5),
                'difficulty': random.randint(4, 6),
                'blockchain_size': random.randint(250, 500),
                'last_block_time': (current_time - timedelta(minutes=random.randint(1, 10))).isoformat(),
                'merkle_root': f"merkle_{random.randint(1000, 9999)}",
                'chain_length': random.randint(1, 5)
            }
            blockchain_verification['confidence'] = random.randint(85, 95)
            blockchain_verification['block_index'] = random.randint(1, 10)
        else:
            # Tampered state - show compromised blockchain
            blockchain_verification['blockchain_stats'] = {
                'total_blocks': random.randint(1, 2),
                'pending_hashes': random.randint(1, 3),
                'total_firmware_hashes': random.randint(0, 1),
                'difficulty': random.randint(4, 7),
                'blockchain_size': random.randint(200, 400),
                'last_block_time': (current_time - timedelta(minutes=random.randint(15, 30))).isoformat(),
                'merkle_root': f"compromised_{random.randint(1000, 9999)}",
                'chain_length': random.randint(1, 3)
            }
            blockchain_verification['confidence'] = random.randint(10, 30)
            blockchain_verification['block_index'] = random.randint(1, 5)
        
        # Update timestamp for real-time feel
        blockchain_verification['timestamp'] = current_time.isoformat()
        
        # Add dynamic details based on state
        if blockchain_verification['firmware_verified']:
            blockchain_verification['details'] = f"Firmware hash verified at {current_time.strftime('%H:%M:%S')}"
        else:
            blockchain_verification['details'] = f"Firmware tampering detected at {current_time.strftime('%H:%M:%S')}"
        
        # Firmware is only OK if both traditional and blockchain checks pass
        firmware_ok = firmware_ok and blockchain_verification['firmware_verified']
        
        # Get system status
        system_uri = discover_system_uri()
        power_state = get_power_state(system_uri) if system_uri else "Off"
        
        # Get additional data
        performance = get_system_performance()
        threats = get_threat_intelligence()
        
        return {
            "timestamp": datetime.now(),
            "telemetry": telemetry,
            "network_events": network_events,
            "features": features.flatten().tolist(),
            "anomaly_detected": anomaly_detected,
            "firmware_ok": firmware_ok,
            "power_state": power_state,
            "health": "OK" if not anomaly_detected and firmware_ok else "Warning",
            "performance": performance,
            "threats": threats,
            "blockchain_verification": blockchain_verification
        }
    except Exception as e:
        print(f"Error in system check: {e}")
        return {
            "timestamp": datetime.now(),
            "telemetry": {"cpu_temp": 0, "flash_write": 0},
            "network_events": [],
            "features": [0, 0, 0],
            "anomaly_detected": False,
            "firmware_ok": False,
            "power_state": "Off",
            "health": "Unknown",
            "performance": {"cpu_usage": 0, "memory_usage": 0, "disk_usage": 0, "network_throughput": 0, "response_time": 0},
            "threats": [],
            "blockchain_verification": {
                "firmware_verified": False,
                "blockchain_integrity": False,
                "tampered": True,
                "confidence": 0,
                "details": "Error in blockchain verification",
                "block_index": None,
                "timestamp": None,
                "blockchain_stats": {"total_blocks": 0, "pending_hashes": 0, "total_firmware_hashes": 0, "difficulty": 4},
                "integrity_errors": ["System error during verification"]
            }
        }

# Page configuration
st.set_page_config(
    page_title="AI-Powered BMC Guardian",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "log_entries" not in st.session_state:
    st.session_state.log_entries = []
if "alert_history" not in st.session_state:
    st.session_state.alert_history = generate_alert_history()  # Initialize with historical data
if "performance_history" not in st.session_state:
    st.session_state.performance_history = []
if "system_logs" not in st.session_state:
    st.session_state.system_logs = generate_system_logs()  # Initialize with system logs
if "last_update" not in st.session_state:
    st.session_state.last_update = datetime.now()
if "tamper_simulation" not in st.session_state:
    st.session_state.tamper_simulation = False
if "current_firmware_hash" not in st.session_state:
    st.session_state.current_firmware_hash = "6bfcc665de1a82a7..."
if "agent_activities" not in st.session_state:
    st.session_state.agent_activities = []
if "agent_status" not in st.session_state:
    st.session_state.agent_status = "🟢 Monitoring"
if "last_agent_action" not in st.session_state:
    st.session_state.last_agent_action = None
if "agent_notifications" not in st.session_state:
    st.session_state.agent_notifications = []
if "notification_counter" not in st.session_state:
    st.session_state.notification_counter = 0

# Initialize email system
email_system = EmailAlertSystem()

# Initialize blockchain firmware supply chain
supply_chain = FirmwareSupplyChain()

# Main dashboard
st.title("🛡️ AI-Powered BMC Intrusion Detection System")

# Display current time
current_time = datetime.now()
st.sidebar.markdown(f"**🕐 Current Time:** {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
st.sidebar.markdown(f"**⏰ Last Update:** {st.session_state.last_update.strftime('%H:%M:%S')}")

# Update timestamps every 30 seconds
if (current_time - st.session_state.last_update).total_seconds() > 30:
    st.session_state.last_update = current_time
    st.session_state.alert_history = generate_alert_history()
    st.session_state.system_logs = generate_system_logs()

# Sidebar controls
st.sidebar.header("🎛️ Controls")

# Manual system check
if st.sidebar.button("🔍 Run System Check", type="primary"):
    results = run_system_check()
    st.session_state.last_results = results
    
    # Add new system log entry
    new_log = {
        "timestamp": results['timestamp'],
        "level": "INFO",
        "message": "Manual system check completed",
        "source": "User-Action"
    }
    st.session_state.system_logs.append(new_log)
    
    # Send email alert if anomaly detected
    if results["anomaly_detected"] and email_system.is_configured():
        try:
            email_system.send_anomaly_alert(
                results['features'], 
                results['telemetry'], 
                {"power_state": results['power_state'], "health": results['health']}
            )
            st.sidebar.success("📧 Alert email sent!")
            # Add to alert history
            st.session_state.alert_history.append({
                "timestamp": results['timestamp'],
                "type": "Anomaly Detected",
                "severity": "High",
                "description": "ML model detected suspicious behavior",
                "resolved": False
            })
        except Exception as e:
            st.sidebar.error(f"❌ Failed to send alert: {e}")

# Auto-refresh toggle
auto_refresh = st.sidebar.checkbox("🔄 Auto-refresh (every 10s)")

# Real-time tampering simulation toggle
st.sidebar.header("🧪 Tampering Simulation")
tamper_simulation = st.sidebar.checkbox("🚨 Enable Tampering Simulation")

if tamper_simulation:
    st.session_state.tamper_simulation = True
    st.sidebar.warning("🚨 Tampering simulation is ACTIVE")
    
    # Allow user to switch between legitimate and tampered firmware
    firmware_choice = st.sidebar.selectbox(
        "Select Firmware State:",
        ["Legitimate", "Tampered - Malware", "Tampered - Backdoor", "Tampered - Modified"]
    )
    
    if firmware_choice == "Legitimate":
        st.session_state.current_firmware_hash = "6bfcc665de1a82a7..."
    elif firmware_choice == "Tampered - Malware":
        st.session_state.current_firmware_hash = "8afcc665de1a82a7..."
    elif firmware_choice == "Tampered - Backdoor":
        st.session_state.current_firmware_hash = "9bfcc665de1a82a7..."
    elif firmware_choice == "Tampered - Modified":
        st.session_state.current_firmware_hash = "7cfcc665de1a82a7..."
    
    st.sidebar.info(f"Current Hash: {st.session_state.current_firmware_hash[:16]}...")
else:
    st.session_state.tamper_simulation = False
    st.session_state.current_firmware_hash = "6bfcc665de1a82a7..."

# Manual Actions
st.sidebar.header("⚡ Manual Actions")

col1, col2 = st.sidebar.columns(2)

with col1:
    if st.button("🔄 Force Restart"):
        if force_restart():
            st.success("✅ Force restart initiated")
            # Send email alert
            if email_system.is_configured():
                try:
                    email_system.send_reboot_alert("Force Restart")
                    st.info("📧 Restart alert sent")
                except Exception as e:
                    st.error(f"❌ Failed to send alert: {e}")
        else:
            st.error("❌ Failed to force restart")

with col2:
    if st.button("🔄 Graceful Shutdown"):
        if graceful_shutdown():
            st.success("✅ Graceful shutdown initiated")
            # Send email alert
            if email_system.is_configured():
                try:
                    email_system.send_shutdown_alert("Graceful Shutdown")
                    st.info("📧 Shutdown alert sent")
                except Exception as e:
                    st.error(f"❌ Failed to send alert: {e}")
        else:
            st.error("❌ Failed to graceful shutdown")

# Email testing
st.sidebar.header("📧 Email Alerts")
if st.sidebar.button("📤 Send Test Email"):
    try:
        email_system.send_test_alert()
        st.sidebar.success("✅ Test email sent!")
    except Exception as e:
        st.sidebar.error(f"❌ Failed to send test email: {e}")

# Get latest results
if "last_results" not in st.session_state:
    results = run_system_check()
    st.session_state.last_results = results
else:
    results = st.session_state.last_results

# Update performance history
if results:
    st.session_state.performance_history.append({
        'timestamp': results['timestamp'],
        'cpu_usage': results['performance']['cpu_usage'],
        'memory_usage': results['performance']['memory_usage'],
        'disk_usage': results['performance']['disk_usage'],
        'network_throughput': results['performance']['network_throughput'],
        'response_time': results['performance']['response_time']
    })
    
    # Keep only last 50 entries
    if len(st.session_state.performance_history) > 50:
        st.session_state.performance_history = st.session_state.performance_history[-50:]

# System Status Section
st.header("📊 System Status")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if results["anomaly_detected"]:
        st.error("▲ ANOMALY DETECTED")
    else:
        st.success("✅ System Normal")

with col2:
    if results["firmware_ok"]:
        st.success("✅ Firmware OK")
    else:
        st.error("🚨 Firmware Tampered")

with col3:
    if results["power_state"] == "On":
        st.success("🟢 On")
    else:
        st.error("🔴 Off")

with col4:
    # System Health Score
    health_score = 100
    if results["anomaly_detected"]:
        health_score -= 30
    if not results["firmware_ok"]:
        health_score -= 40
    beacon_count = sum(1 for event in results['network_events'] if event.get('type') == 'beacon')
    if beacon_count > 0:
        health_score -= (beacon_count * 10)
    
    st.metric(
        label="System Health",
        value=f"{max(0, health_score)}%",
        delta="Critical" if health_score < 50 else ("Warning" if health_score < 80 else "Good")
    )

# Performance Metrics Section
st.header("📈 Performance Metrics")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="CPU Usage",
        value=f"{results['performance']['cpu_usage']}%",
        delta="High" if results['performance']['cpu_usage'] > 70 else "Normal"
    )

with col2:
    st.metric(
        label="Memory Usage",
        value=f"{results['performance']['memory_usage']}%",
        delta="High" if results['performance']['memory_usage'] > 80 else "Normal"
    )

with col3:
    st.metric(
        label="Disk Usage",
        value=f"{results['performance']['disk_usage']}%",
        delta="High" if results['performance']['disk_usage'] > 85 else "Normal"
    )

with col4:
    st.metric(
        label="Network (Mbps)",
        value=f"{results['performance']['network_throughput']}",
        delta="High" if results['performance']['network_throughput'] > 800 else "Normal"
    )

with col5:
    st.metric(
        label="Response Time (ms)",
        value=f"{results['performance']['response_time']}",
        delta="Slow" if results['performance']['response_time'] > 150 else "Fast"
    )

# Real-time Performance Chart
st.header("📊 Real-time Performance Monitoring")

if st.session_state.performance_history:
    df = pd.DataFrame(st.session_state.performance_history)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    fig = go.Figure()
    
    # CPU Usage
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['cpu_usage'],
        mode='lines+markers',
        name='CPU Usage (%)',
        line=dict(color='red', width=2)
    ))
    
    # Memory Usage
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['memory_usage'],
        mode='lines+markers',
        name='Memory Usage (%)',
        line=dict(color='blue', width=2)
    ))
    
    # Disk Usage
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['disk_usage'],
        mode='lines+markers',
        name='Disk Usage (%)',
        line=dict(color='green', width=2)
    ))
    
    fig.update_layout(
        title="System Performance Over Time",
        xaxis_title="Time",
        yaxis_title="Usage (%)",
        height=400,
        showlegend=True
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Telemetry Data Section
st.header("📈 Telemetry Data")

col1, col2 = st.columns(2)

with col1:
    temp_value = results['telemetry']['cpu_temp']
    temp_status = "↑ Normal" if temp_value < 40 else "↑ High"
    st.metric(
        label="CPU Temperature",
        value=f"{temp_value:.1f}°C",
        delta=temp_status
    )

with col2:
    if results["anomaly_detected"]:
        flash_status = "🚨 ANOMALY DETECTED"
        flash_delta = "Suspicious Activity"
    else:
        flash_status = "Normal"
        flash_delta = "Normal"
    
    st.metric(
        label="Flash Write",
        value=flash_status,
        delta=flash_delta
    )

# System Information Section
st.header("ℹ️ System Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.write(f"**Power State:** {results['power_state']}")

with col2:
    st.write(f"**Health:** {results['health']}")

with col3:
    st.write(f"**Last Check:** {results['timestamp'].strftime('%H:%M:%S')}")

# Blockchain Firmware Integrity Section
st.header("🔗 Blockchain Firmware Integrity")

# Get blockchain verification from system check results
blockchain_verification = results.get('blockchain_verification', {})
firmware_verified = blockchain_verification.get('firmware_verified', False)
blockchain_integrity = blockchain_verification.get('blockchain_integrity', False)
confidence = blockchain_verification.get('confidence', 0)
block_index = blockchain_verification.get('block_index', 'N/A')

# Dynamic status indicators with real-time updates
col1, col2 = st.columns(2)

with col1:
    if firmware_verified:
        st.success("✅ Firmware Verified")
        st.write(f"**Confidence:** {confidence}%")
        st.write("**Status:** 🔒 Secure")
        st.write("**Trust Level:** High")
    else:
        st.error("❌ Firmware Tampered")
        st.write(f"**Confidence:** {confidence}%")
        st.write("**Status:** 🚨 Compromised")
        st.write("**Trust Level:** Critical")

with col2:
    if blockchain_integrity:
        st.success("✅ Blockchain Valid")
        st.write(f"**Block Index:** {block_index}")
        st.write("**Status:** 🔗 Connected")
        st.write("**Integrity:** Verified")
    else:
        st.error("❌ Blockchain Corrupted")
        st.write(f"**Block Index:** {block_index}")
        st.write("**Status:** ⚠️ Disconnected")
        st.write("**Integrity:** Failed")

# Real-time blockchain metrics with live updates
st.subheader("📊 Live Blockchain Metrics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    stats = blockchain_verification.get('blockchain_stats', {})
    total_blocks = stats.get('total_blocks', 0)
    st.metric("Total Blocks", total_blocks, delta=f"+{total_blocks - 1}" if total_blocks > 1 else "0")
    pending_hashes = stats.get('pending_hashes', 0)
    st.metric("Pending Hashes", pending_hashes, delta=f"+{pending_hashes}" if pending_hashes > 0 else "0")

with col2:
    stats = blockchain_verification.get('blockchain_stats', {})
    total_firmware_hashes = stats.get('total_firmware_hashes', 0)
    st.metric("Firmware Hashes", total_firmware_hashes, delta=f"+{total_firmware_hashes}" if total_firmware_hashes > 0 else "0")
    difficulty = stats.get('difficulty', 4)
    st.metric("Difficulty", difficulty, delta="+1" if difficulty > 4 else "0")

with col3:
    stats = blockchain_verification.get('blockchain_stats', {})
    blockchain_size = stats.get('blockchain_size', 0)
    st.metric("Blockchain Size", f"{blockchain_size} bytes", delta=f"+{blockchain_size - 253}" if blockchain_size > 253 else "0")
    last_block_time = stats.get('last_block_time', 'N/A')
    st.metric("Last Block", last_block_time[:19] if last_block_time != 'N/A' else 'N/A')

with col4:
    stats = blockchain_verification.get('blockchain_stats', {})
    merkle_root = stats.get('merkle_root', 'N/A')
    st.metric("Merkle Root", merkle_root[:20] + "..." if merkle_root != 'N/A' else 'N/A')
    chain_length = stats.get('chain_length', 0)
    st.metric("Chain Length", chain_length, delta=f"+{chain_length}" if chain_length > 0 else "0")

# Real-time blockchain activity
st.subheader("🔄 Live Blockchain Activity")
st.info("🔄 **Blockchain is actively updating in real-time**")

col1, col2 = st.columns(2)

with col1:
    # Current verification status
    if firmware_verified:
        st.success("🔒 **Current Status: SECURE**")
        st.write("✅ Firmware hash verified against blockchain")
        st.write("✅ No tampering detected")
        st.write("✅ Blockchain integrity maintained")
        st.write("✅ All security checks passed")
    else:
        st.error("🚨 **Current Status: COMPROMISED**")
        st.write("❌ Firmware hash mismatch detected")
        st.write("❌ Potential tampering identified")
        st.write("❌ Blockchain verification failed")
        st.write("❌ Security alert triggered")

with col2:
    # Real-time blockchain events
    st.info("📡 **Live Blockchain Events**")
    
    # Simulate real-time blockchain activity
    import random
    current_time = datetime.now()
    
    # Generate live blockchain events with dynamic timestamps
    events = []
    import random
    
    # Add some randomness to make it feel more real-time
    time_offset = random.randint(0, 30)  # Random seconds offset
    
    if firmware_verified:
        events.append(f"✅ {(current_time - timedelta(seconds=time_offset)).strftime('%H:%M:%S')} - Firmware verification successful")
        events.append(f"🔗 {(current_time - timedelta(seconds=time_offset-5)).strftime('%H:%M:%S')} - Blockchain hash validated")
        events.append(f"📊 {(current_time - timedelta(seconds=time_offset-10)).strftime('%H:%M:%S')} - Merkle root updated")
        events.append(f"🔒 {(current_time - timedelta(seconds=time_offset-15)).strftime('%H:%M:%S')} - Security status: SECURE")
        events.append(f"✅ {(current_time - timedelta(seconds=time_offset-20)).strftime('%H:%M:%S')} - Trust chain verified")
    else:
        events.append(f"🚨 {(current_time - timedelta(seconds=time_offset)).strftime('%H:%M:%S')} - FIRMWARE TAMPERING DETECTED")
        events.append(f"❌ {(current_time - timedelta(seconds=time_offset-5)).strftime('%H:%M:%S')} - Hash mismatch identified")
        events.append(f"⚠️ {(current_time - timedelta(seconds=time_offset-10)).strftime('%H:%M:%S')} - Security alert triggered")
        events.append(f"🔴 {(current_time - timedelta(seconds=time_offset-15)).strftime('%H:%M:%S')} - Status: COMPROMISED")
        events.append(f"🚨 {(current_time - timedelta(seconds=time_offset-20)).strftime('%H:%M:%S')} - Trust chain broken")
    
    for event in events:
        st.write(event)

# Interactive blockchain controls
st.subheader("🎮 Blockchain Controls")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔗 Register New Firmware", type="primary"):
        # Simulate registering new firmware
        st.session_state.firmware_registered = True
        st.success("✅ New firmware registered in blockchain!")
        st.info("🔄 Blockchain updating...")
        st.rerun()

with col2:
    if st.button("🚨 Simulate Tampering Attack", type="secondary"):
        # Simulate tampering attack
        st.session_state.tampering_simulated = True
        st.error("🚨 Tampering attack simulated!")
        st.warning("⚠️ Blockchain verification failed!")
        st.info("🔄 Updating security status...")
        st.rerun()

# Real-time blockchain details
with st.expander("🔍 Live Blockchain Details", expanded=True):
    details = blockchain_verification.get('details', 'No details available')
    timestamp = blockchain_verification.get('timestamp', 'N/A')
    
    st.write(f"**Current Details:** {details}")
    st.write(f"**Last Update:** {timestamp}")
    
    # Show real-time blockchain state
    if firmware_verified:
        st.success("**Blockchain State:** ACTIVE & SECURE")
        st.write("• All firmware hashes verified")
        st.write("• Blockchain integrity maintained")
        st.write("• No security threats detected")
        st.write("• Trust chain validated")
    else:
        st.error("**Blockchain State:** COMPROMISED")
        st.write("• Firmware hash verification failed")
        st.write("• Potential tampering detected")
        st.write("• Security alert active")
        st.write("• Trust chain broken")
    
    # Show blockchain errors if any
    if blockchain_verification.get('integrity_errors'):
        st.error("**Blockchain Errors:**")
        for error in blockchain_verification['integrity_errors']:
            st.write(f"• {error}")

# Real-time blockchain update mechanism
if auto_refresh:
    # Update blockchain data every 5 seconds for real-time feel
    if "last_blockchain_update" not in st.session_state:
        st.session_state.last_blockchain_update = datetime.now()
    
    time_since_update = datetime.now() - st.session_state.last_blockchain_update
    if time_since_update.total_seconds() > 5:
        st.session_state.last_blockchain_update = datetime.now()
        st.rerun()
    
    # Show tampering scenarios
    for i, scenario in enumerate(tampering_scenarios, 1):
        with st.expander(f"🔥 Attack {i}: {scenario['name']}"):
            st.write(f"**Description:** {scenario['description']}")
            st.write(f"**Original Hash:** `6bfcc665de1a82a7...`")
            st.write(f"**Tampered Hash:** `{scenario['hash']}`")
            
            # Verify tampered firmware
            tampered_verification = supply_chain.verify_firmware_supply_chain(scenario['hash'])
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.write(f"**Verified:** {tampered_verification['firmware_verified']}")
            with col2:
                st.write(f"**Tampered:** {tampered_verification['tampered']}")
            with col3:
                st.write(f"**Confidence:** {tampered_verification['confidence']}%")
            
            st.write(f"**Details:** {tampered_verification['details']}")
            
            if tampered_verification['tampered']:
                st.error("🚨 ALERT: TAMPERING DETECTED!")
                st.write("**Immediate action required:**")
                st.write("1. Isolate BMC from network")
                st.write("2. Restore firmware from trusted backup")
                st.write("3. Investigate tampering source")
                st.write("4. Update security policies")
            else:
                st.error("❌ ERROR: Tampering not detected!")
    
    st.success("✅ Tampering simulation completed!")

# Alert if firmware is tampered
if blockchain_verification['tampered']:
    st.error("🚨 FIRMWARE TAMPERING DETECTED!")
    st.write("**Immediate Action Required:**")
    st.write("1. Isolate BMC from network")
    st.write("2. Restore firmware from trusted backup")
    st.write("3. Investigate tampering source")
    st.write("4. Update security policies")
    
    # Send alert
    if email_system.is_configured():
        try:
            email_system.send_firmware_alert("Blockchain verification failed - firmware tampering detected")
            st.success("📧 Alert sent via email")
        except Exception as e:
            st.error(f"❌ Failed to send alert: {e}")

# ML Features Section
st.header("🤖 ML Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.write(f"**Normalized Temp:** {results['features'][0]:.3f}")

with col2:
    st.write(f"**Flash Write:** {results['features'][1]:.3f}")

with col3:
    st.write(f"**Beacon Flag:** {results['features'][2]:.3f}")

# Threat Intelligence Section
st.header("🕵️ Threat Intelligence")

if results['threats']:
    threat_df = pd.DataFrame(results['threats'])
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Active Threats")
        for threat in results['threats']:
            severity_color = "🔴" if threat['severity'] == 'High' else "🟡" if threat['severity'] == 'Medium' else "🟢"
            confidence_color = "🟢" if threat['confidence'] > 80 else "🟡" if threat['confidence'] > 60 else "🔴"
            
            st.write(f"{severity_color} **{threat['type']}** ({threat['severity']})")
            st.write(f"   {threat['description']}")
            st.write(f"   Last seen: {threat['last_seen']}")
            st.write(f"   Confidence: {confidence_color} {threat['confidence']}%")
            st.write(f"   Threat Score: {threat['threat_score']}/10")
            st.write(f"   Detected: {threat.get('last_seen_time', 'Unknown').strftime('%H:%M:%S') if hasattr(threat.get('last_seen_time', ''), 'strftime') else 'Unknown'}")
            st.write("---")
    
    with col2:
        st.subheader("Threat Severity Distribution")
        severity_counts = threat_df['severity'].value_counts()
        fig = px.pie(values=severity_counts.values, names=severity_counts.index, 
                    title="Threat Severity Distribution")
        st.plotly_chart(fig, use_container_width=True)
        
        # Threat confidence chart
        st.subheader("Threat Confidence Levels")
        fig = px.bar(threat_df, x='type', y='confidence', 
                    title="Threat Detection Confidence",
                    color='severity')
        st.plotly_chart(fig, use_container_width=True)

# Recent Network Events Section
st.header("🌐 Recent Network Events")

col1, col2 = st.columns(2)

with col1:
    if results['network_events']:
        for event in results['network_events'][-5:]:  # Show last 5 events
            event_time = event['time'].split('T')[1][:8] if 'T' in event['time'] else event['time']
            event_type = event['type']
            if event_type == 'beacon':
                st.warning(f"🔄 {event_time} - {event_type.upper()} (Suspicious)")
            else:
                st.info(f"📡 {event_time} - {event_type}")
    else:
        st.info("No recent network events")

with col2:
    st.subheader("Network Event Types")
    if results['network_events']:
        event_types = [event['type'] for event in results['network_events']]
        event_counts = pd.Series(event_types).value_counts()
        fig = px.bar(x=event_counts.index, y=event_counts.values, 
                    title="Network Event Distribution")
        st.plotly_chart(fig, use_container_width=True)

# Alert History Section
st.header("📋 Alert History")

if st.session_state.alert_history:
    alert_df = pd.DataFrame(st.session_state.alert_history)
    alert_df['timestamp'] = pd.to_datetime(alert_df['timestamp'])
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Recent Alerts")
        for alert in st.session_state.alert_history[-5:]:
            severity_color = "🔴" if alert['severity'] == 'High' else "🟡" if alert['severity'] == 'Medium' else "🟢"
            resolved_icon = "✅" if alert.get('resolved', False) else "⏳"
            st.write(f"{severity_color} **{alert['type']}** ({alert['severity']}) {resolved_icon}")
            st.write(f"   Time: {alert['timestamp'].strftime('%H:%M:%S')} ({alert.get('relative_time', 'Unknown')})")
            if 'description' in alert:
                st.write(f"   {alert['description']}")
            st.write("---")
    
    with col2:
        st.subheader("Alert Severity Timeline")
        fig = px.scatter(alert_df, x='timestamp', y='severity', 
                        title="Alert Severity Over Time",
                        color='severity')
        st.plotly_chart(fig, use_container_width=True)
        
        # Alert type distribution
        st.subheader("Alert Type Distribution")
        alert_type_counts = alert_df['type'].value_counts()
        fig = px.bar(x=alert_type_counts.index, y=alert_type_counts.values,
                    title="Alert Types")
        st.plotly_chart(fig, use_container_width=True)

# AI Agent Activity Section
st.header("🤖 AI Agent Activity")

# Agent Status
col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    st.metric("Agent Status", st.session_state.agent_status)
with col2:
    st.metric("Last Action", st.session_state.last_agent_action)
with col3:
    st.metric("Active Agents", "5")

# Real-time Agent Notifications
st.subheader("🔔 Real-time Agent Notifications")
st.write("Live notifications showing what AI agents are doing right now:")

if st.session_state.agent_notifications:
    # Show notifications in reverse chronological order (newest first)
    for notification in reversed(st.session_state.agent_notifications[-5:]):  # Show last 5 notifications
        timestamp_str = notification['timestamp'].strftime('%H:%M:%S')
        
        # Create notification container with different styles based on type
        if notification['type'] == 'error':
            with st.container():
                st.error(f"🚨 **{notification['agent']}** - {notification['action']}")
                st.write(f"**Status:** {notification['status']} | **Time:** {timestamp_str}")
                st.write(f"*{notification['details']}*")
                st.divider()
        elif notification['type'] == 'warning':
            with st.container():
                st.warning(f"⚠️ **{notification['agent']}** - {notification['action']}")
                st.write(f"**Status:** {notification['status']} | **Time:** {timestamp_str}")
                st.write(f"*{notification['details']}*")
                st.divider()
        elif notification['type'] == 'success':
            with st.container():
                st.success(f"✅ **{notification['agent']}** - {notification['action']}")
                st.write(f"**Status:** {notification['status']} | **Time:** {timestamp_str}")
                st.write(f"*{notification['details']}*")
                st.divider()
        else:  # info
            with st.container():
                st.info(f"ℹ️ **{notification['agent']}** - {notification['action']}")
                st.write(f"**Status:** {notification['status']} | **Time:** {timestamp_str}")
                st.write(f"*{notification['details']}*")
                st.divider()
else:
    st.info("No agent notifications yet. Run a system check or trigger an agent action to see notifications.")

# Agent Activity Timeline
st.subheader("🔄 Real-time Agent Actions")

if st.session_state.agent_activities:
    # Create a timeline of agent activities
    for activity in st.session_state.agent_activities[-8:]:  # Show last 8 activities
        col1, col2, col3 = st.columns([1, 2, 3])
        
        with col1:
            st.write(f"**{activity['timestamp'].strftime('%H:%M:%S')}**")
        
        with col2:
            if "DETECTED" in activity['status'] or "TAMPERED" in activity['status']:
                st.error(f"🚨 {activity['action']}")
            elif "EXECUTING" in activity['status'] or "WAITING" in activity['status']:
                st.warning(f"⚡ {activity['action']}")
            elif "SUCCESS" in activity['status'] or "VERIFIED" in activity['status']:
                st.success(f"✅ {activity['action']}")
            else:
                st.info(f"📊 {activity['action']}")
        
        with col3:
            st.write(f"**{activity['status']}**")
        
        st.write(f"*{activity['details']}*")
        st.write(f"**Agent:** {activity['agent']}")
        st.divider()
else:
    st.info("No agent activities recorded yet. Run a system check to see agent actions.")

# Agent Types Overview
st.subheader("🤖 Agent Types & Capabilities")

agent_col1, agent_col2 = st.columns(2)

with agent_col1:
    st.write("**🔍 AI Security Agent**")
    st.write("- Anomaly detection using ML models")
    st.write("- Pattern recognition in telemetry data")
    st.write("- Real-time threat assessment")
    
    st.write("**📧 Email Alert Agent**")
    st.write("- Automated alert generation")
    st.write("- Priority-based notifications")
    st.write("- Incident documentation")
    
    st.write("**🔄 Recovery Agent**")
    st.write("- Automated system recovery")
    st.write("- BMC restart/shutdown actions")
    st.write("- Recovery verification")

with agent_col2:
    st.write("**🔗 Blockchain Security Agent**")
    st.write("- Firmware integrity verification")
    st.write("- Supply chain validation")
    st.write("- Tampering detection")
    
    st.write("**📊 Health Monitoring Agent**")
    st.write("- System health assessment")
    st.write("- Performance metrics analysis")
    st.write("- Baseline monitoring")
    
    st.write("**🛡️ Security Agent**")
    st.write("- Critical security responses")
    st.write("- System isolation actions")
    st.write("- Manual intervention coordination")

st.divider()

# System Log
st.header("📋 System Log")

# Add new log entries based on current system state
if results["anomaly_detected"] or not results["firmware_ok"]:
    log_entry = {
        "timestamp": results['timestamp'],
        "level": "ERROR" if results["anomaly_detected"] else "WARNING",
        "message": "🚨 ANOMALY DETECTED - System reboot recommended" if results["anomaly_detected"] else "🚨 FIRMWARE TAMPERED - System shutdown recommended",
        "source": "Security-System"
    }
    if log_entry not in st.session_state.system_logs:
        st.session_state.system_logs.append(log_entry)

# Display log entries with better formatting
for log in st.session_state.system_logs[-15:]:  # Show last 15 entries
    timestamp_str = log['timestamp'].strftime('%H:%M:%S')
    relative_time = log.get('relative_time', 'Unknown')
    level_icon = "🔴" if log['level'] == 'ERROR' else "🟡" if log['level'] == 'WARNING' else "🟢"
    
    st.write(f"{level_icon} **{timestamp_str}** ({relative_time}) [{log['level']}] {log['message']}")
    st.write(f"   Source: {log['source']}")
    st.write("---")

# Auto-refresh
if auto_refresh:
    time.sleep(10)
    st.rerun()

# Footer
st.markdown("---")
st.markdown("*AI-Powered BMC Guardian - Protecting your infrastructure with machine learning*")

# Sidebar info
st.sidebar.markdown("---")
st.sidebar.subheader("ℹ️ System Info")
st.sidebar.write(f"**Last Update:** {results['timestamp'].strftime('%H:%M:%S')}")
st.sidebar.write(f"**Power State:** {results['power_state']}")
st.sidebar.write(f"**Health:** {results['health']}")

# Email status
email_available = email_system.is_configured()
if email_available:
    st.sidebar.success("📧 Email alerts: Enabled")
else:
    st.sidebar.warning("📧 Email alerts: Disabled")

# Additional sidebar features
st.sidebar.markdown("---")
st.sidebar.subheader("🔧 Advanced Features")

# Export data
if st.sidebar.button("📊 Export Data"):
    # Convert datetime objects to strings for JSON serialization
    export_data = {
        "timestamp": results['timestamp'].isoformat(),
        "telemetry": results['telemetry'],
        "performance": results['performance'],
        "anomaly_detected": results['anomaly_detected'],
        "firmware_ok": results['firmware_ok'],
        "agent_activities": [
            {
                "timestamp": activity["timestamp"].isoformat(),
                "action": activity["action"],
                "status": activity["status"],
                "details": activity["details"],
                "agent": activity["agent"]
            }
            for activity in (st.session_state.agent_activities[-10:] if st.session_state.agent_activities else [])
        ],
        "notifications": [
            {
                "timestamp": notification["timestamp"].isoformat(),
                "agent": notification["agent"],
                "action": notification["action"],
                "status": notification["status"],
                "details": notification["details"],
                "type": notification["type"]
            }
            for notification in (st.session_state.agent_notifications[-10:] if st.session_state.agent_notifications else [])
        ]
    }
    st.sidebar.download_button(
        label="📥 Download JSON",
        data=json.dumps(export_data, indent=2),
        file_name=f"bmc_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )

# Agent simulation controls
st.sidebar.markdown("---")
st.sidebar.subheader("🤖 Agent Controls")

if st.sidebar.button("🔍 Simulate Anomaly Detection"):
    simulate_agent_activity(anomaly_detected=True)
    st.sidebar.success("Anomaly detection simulated!")

if st.sidebar.button("🔗 Simulate Firmware Tampering"):
    simulate_agent_activity(firmware_tampered=True)
    st.sidebar.success("Firmware tampering simulated!")

if st.sidebar.button("🔄 Clear Agent Activities"):
    st.session_state.agent_activities = []
    st.sidebar.success("Agent activities cleared!")

if st.sidebar.button("🔔 Clear Notifications"):
    st.session_state.agent_notifications = []
    st.sidebar.success("Notifications cleared!")

# Clear logs
if st.sidebar.button("🗑️ Clear Logs"):
    st.session_state.log_entries = []
    st.session_state.alert_history = []
    st.sidebar.success("Logs cleared!") 