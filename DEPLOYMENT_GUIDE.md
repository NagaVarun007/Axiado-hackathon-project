# 🚀 Production Deployment Guide

## AI-Powered BMC Intrusion Detection System

### 📋 Prerequisites

1. **Python Environment:**
   ```bash
   python -m pip install -r requirements.txt
   ```

2. **Docker (for BMC simulation):**
   ```bash
   # Install Docker Desktop for Windows
   # Or use existing BMC hardware
   ```

3. **Email Configuration:**
   ```bash
   # Configure email_config.json with real SMTP credentials
   # See EMAIL_SETUP.md for detailed instructions
   ```

### 🏭 Production Deployment Steps

#### Step 1: Environment Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd SVD

# Install dependencies
pip install -r requirements.txt

# Configure email alerts
# Edit email_config.json with your SMTP settings
```

#### Step 2: BMC Configuration
```bash
# For real BMC hardware:
# Update BMC URL and credentials in check_redfish.py
BMC = "https://your-bmc-ip:443"
AUTH = ("your-username", "your-password")

# For Docker simulation:
# Ensure OpenBMC container is running
docker ps | grep openbmc
```

#### Step 3: Model Training
```bash
# Train the ML model with your environment data
python ml_model.py

# Verify model file created
ls -la iforest.joblib
```

#### Step 4: Firmware Baseline
```bash
# Initialize firmware integrity baseline
python firmware_check.py
# This creates firmware.hash with baseline hash
```

#### Step 5: Start Monitoring
```bash
# Option A: Run recovery agent (automatic monitoring)
python recovery_agent.py

# Option B: Run dashboard (manual monitoring)
python -m streamlit run dashboard.py

# Option C: Run both (recommended)
# Terminal 1: recovery_agent.py
# Terminal 2: streamlit run dashboard.py
```

### 🔧 Production Configuration

#### 1. Email Alerts Setup
```json
{
  "smtp": {
    "server": "smtp.gmail.com",
    "port": 587,
    "username": "your-production-email@gmail.com",
    "password": "your-app-password"
  },
  "recipients": [
    "admin@company.com",
    "security@company.com",
    "noc@company.com"
  ],
  "alerts": {
    "anomaly": true,
    "firmware_tamper": true,
    "system_reboot": true,
    "system_shutdown": true
  }
}
```

#### 2. BMC Credentials
```python
# In check_redfish.py, recovery_agent.py, dashboard.py
BMC = "https://your-bmc-ip:443"
AUTH = ("admin", "secure-password")
```

#### 3. Monitoring Schedule
```bash
# Create systemd service for automatic startup
sudo nano /etc/systemd/system/bmc-monitor.service

[Unit]
Description=BMC Intrusion Detection System
After=network.target

[Service]
Type=simple
User=bmc-monitor
WorkingDirectory=/opt/bmc-monitor
ExecStart=/usr/bin/python3 recovery_agent.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### 🛡️ Security Considerations

#### 1. Credential Management
- Use environment variables for sensitive data
- Implement credential rotation
- Use service accounts with minimal privileges

#### 2. Network Security
- Use HTTPS for all BMC communications
- Implement network segmentation
- Monitor BMC access logs

#### 3. Alert Security
- Encrypt email communications
- Use secure SMTP (STARTTLS)
- Implement alert verification

### 📊 Monitoring and Maintenance

#### Daily Checks:
```bash
# Check system status
python check_redfish.py

# Verify ML model performance
python ml_model.py --test

# Review alert logs
tail -f bmc_monitor.log
```

#### Weekly Maintenance:
```bash
# Retrain ML model with new data
python ml_model.py --retrain

# Update firmware baseline
python firmware_check.py --update-baseline

# Review and clean logs
python cleanup_logs.py
```

#### Monthly Tasks:
```bash
# Security audit
python security_audit.py

# Performance optimization
python optimize_model.py

# Backup configuration
tar -czf bmc-config-backup-$(date +%Y%m%d).tar.gz *.json *.joblib *.hash
```

### 🚨 Incident Response

#### Anomaly Detected:
1. **Immediate Actions:**
   - Check dashboard for details
   - Review email alerts
   - Verify BMC connectivity

2. **Investigation:**
   - Analyze ML features
   - Check firmware integrity
   - Review network logs

3. **Recovery:**
   - Manual system reboot if needed
   - Document incident
   - Update ML model if necessary

#### Firmware Tampering:
1. **Immediate Actions:**
   - Isolate affected system
   - Document hash differences
   - Alert security team

2. **Recovery:**
   - Restore from known good firmware
   - Update baseline hash
   - Investigate root cause

### 📈 Performance Optimization

#### ML Model Tuning:
```python
# Adjust contamination factor based on environment
model = IsolationForest(contamination=0.05)  # 5% anomaly rate

# Add more features for better detection
features = [temp, flash_write, beacon_flag, network_activity, cpu_usage]
```

#### Alert Thresholds:
```python
# Customize alert sensitivity
ANOMALY_THRESHOLD = 0.8
FIRMWARE_CHECK_INTERVAL = 300  # 5 minutes
```

### 🔄 Continuous Improvement

#### 1. Data Collection
- Log all telemetry data
- Record anomaly events
- Track false positives/negatives

#### 2. Model Updates
- Retrain with new data monthly
- Adjust feature weights
- Add new detection methods

#### 3. System Enhancements
- Add more BMC sensors
- Implement advanced ML models
- Integrate with SIEM systems

### 📞 Support and Troubleshooting

#### Common Issues:
1. **BMC Connection Failed:**
   - Check network connectivity
   - Verify credentials
   - Check BMC status

2. **ML Model Errors:**
   - Retrain model with fresh data
   - Check feature extraction
   - Verify data quality

3. **Email Alerts Not Working:**
   - Check SMTP configuration
   - Verify credentials
   - Test with simple email

#### Emergency Contacts:
- **Security Team:** security@company.com
- **IT Support:** support@company.com
- **On-Call Engineer:** +1-555-0123

---

**🎯 Your AI-powered BMC intrusion detection system is now ready for production deployment!** 