# Email Alert Setup Guide

## 📧 Configuring Email Alerts for BMC Intrusion Detection

Your AI-powered BMC intrusion detection system now includes comprehensive email alerts that notify you when anomalies or security issues are detected.

## 🚀 Quick Setup

### Step 1: Configure Email Settings

1. **Edit the email configuration file:**
   ```bash
   # Open email_config.json in your text editor
   notepad email_config.json
   ```

2. **Update with your email settings:**
   ```json
   {
     "smtp": {
       "server": "smtp.gmail.com",
       "port": 587,
       "username": "your-email@gmail.com",
       "password": "your-app-password"
     },
     "recipients": [
       "admin@company.com",
       "security@company.com"
     ],
     "alerts": {
       "anomaly": true,
       "firmware_tamper": true,
       "system_reboot": true,
       "system_shutdown": true
     }
   }
   ```

### Step 2: Gmail Setup (Recommended)

#### For Gmail Users:

1. **Enable 2-Factor Authentication:**
   - Go to your Google Account settings
   - Enable 2-Step Verification

2. **Generate App Password:**
   - Go to Google Account → Security
   - Under "2-Step Verification", click "App passwords"
   - Generate a password for "Mail"
   - Use this password in `email_config.json`

3. **Update Configuration:**
   ```json
   {
     "smtp": {
       "server": "smtp.gmail.com",
       "port": 587,
       "username": "your-gmail@gmail.com",
       "password": "your-16-digit-app-password"
     }
   }
   ```

### Step 3: Other Email Providers

#### Outlook/Hotmail:
```json
{
  "smtp": {
    "server": "smtp-mail.outlook.com",
    "port": 587,
    "username": "your-email@outlook.com",
    "password": "your-password"
  }
}
```

#### Yahoo:
```json
{
  "smtp": {
    "server": "smtp.mail.yahoo.com",
    "port": 587,
    "username": "your-email@yahoo.com",
    "password": "your-app-password"
  }
}
```

#### Custom SMTP Server:
```json
{
  "smtp": {
    "server": "your-smtp-server.com",
    "port": 587,
    "username": "your-username",
    "password": "your-password"
  }
}
```

## 📧 Alert Types

### 1. **Anomaly Detection Alerts**
- **Triggered when:** ML model detects suspicious behavior
- **Content includes:** ML features, telemetry data, system status
- **Severity:** High
- **Subject:** 🚨 BMC Anomaly Detected

### 2. **Firmware Tampering Alerts**
- **Triggered when:** Firmware hash verification fails
- **Content includes:** Expected vs. current hash, security impact
- **Severity:** High
- **Subject:** ⚠️ Firmware Tampering Detected

### 3. **System Reboot Alerts**
- **Triggered when:** Automatic reboot is initiated
- **Content includes:** Recovery action details, system URI
- **Severity:** Medium
- **Subject:** 🔄 System Reboot Initiated

### 4. **System Shutdown Alerts**
- **Triggered when:** Emergency shutdown is initiated
- **Content includes:** Shutdown details, security response
- **Severity:** High
- **Subject:** ⏹️ System Shutdown Initiated

## 🎯 Testing Email Alerts

### Method 1: Dashboard Test
1. **Open the dashboard:** `http://localhost:8501`
2. **Click "📧 Send Test Email"** in the sidebar
3. **Check your email** for the test alert

### Method 2: Command Line Test
```bash
python email_alerts.py
```

### Method 3: Recovery Agent Test
1. **Run the recovery agent:** `python recovery_agent.py`
2. **Trigger an anomaly** by editing `mock_data.py`
3. **Check your email** for automatic alerts

## 🔧 Configuration Options

### Alert Types (Enable/Disable)
```json
{
  "alerts": {
    "anomaly": true,        // Anomaly detection alerts
    "firmware_tamper": true, // Firmware tampering alerts
    "system_reboot": true,   // Reboot action alerts
    "system_shutdown": true  // Shutdown action alerts
  }
}
```

### Multiple Recipients
```json
{
  "recipients": [
    "admin@company.com",
    "security@company.com",
    "oncall@company.com",
    "manager@company.com"
  ]
}
```

### Custom SMTP Settings
```json
{
  "smtp": {
    "server": "your-smtp-server.com",
    "port": 587,
    "username": "your-username",
    "password": "your-password",
    "use_tls": true,
    "use_ssl": false
  }
}
```

## 📊 Email Template Features

### HTML Email Design
- **Professional styling** with company branding
- **Color-coded alerts** by severity
- **Detailed system information** included
- **Recommended actions** for each alert type
- **Mobile-responsive** design

### Alert Content
- **Timestamp** of when alert was generated
- **System metrics** (CPU temp, flash write, etc.)
- **ML features** that triggered the alert
- **Power state** and health information
- **Recommended actions** for response

## 🔒 Security Considerations

### Email Security
- **Use app passwords** instead of regular passwords
- **Enable 2FA** on your email account
- **Use TLS/SSL** for secure transmission
- **Keep credentials secure** and don't commit to Git

### Configuration Security
- **email_config.json** is excluded from Git
- **Credentials are encrypted** in transit
- **Alerts can be disabled** per type
- **Recipients can be customized** per environment

## 🚨 Troubleshooting

### Common Issues:

#### "Authentication Failed"
- **Solution:** Check username/password in config
- **For Gmail:** Use app password, not regular password
- **For Outlook:** Enable "Less secure app access"

#### "Connection Refused"
- **Solution:** Check SMTP server and port
- **Common ports:** 587 (TLS), 465 (SSL), 25 (unencrypted)

#### "No Alerts Being Sent"
- **Solution:** Check alert types are enabled in config
- **Verify:** Recipients list is not empty
- **Test:** Use the dashboard test button

#### "Gmail Blocking"
- **Solution:** Enable "Less secure app access" or use app password
- **Alternative:** Use Gmail API instead of SMTP

## 📈 Advanced Features

### Custom Alert Rules
```python
# Add custom alert conditions
if cpu_temp > 80:
    alert_system.send_alert("high_temperature", details)
```

### Integration with Other Systems
```python
# Send to Slack/Discord
import requests
webhook_url = "https://hooks.slack.com/..."
requests.post(webhook_url, json={"text": "BMC Alert!"})
```

### Alert Escalation
```python
# Escalate critical alerts
if severity == "critical":
    alert_system.send_alert("escalation", details, 
                           recipients=["emergency@company.com"])
```

## ✅ Verification Checklist

- [ ] Email configuration updated with real credentials
- [ ] Test email sent successfully
- [ ] All alert types enabled/disabled as needed
- [ ] Recipients list updated
- [ ] SMTP settings verified
- [ ] Dashboard test button working
- [ ] Recovery agent sending alerts
- [ ] Email templates look professional

## 🎉 Success!

Once configured, your BMC system will automatically send professional email alerts for:
- **Anomaly detection** with ML features
- **Firmware tampering** with hash details
- **System recovery actions** with status updates
- **Emergency shutdowns** with security context

Your AI-powered BMC guardian now has enterprise-grade alerting capabilities! 🛡️📧 