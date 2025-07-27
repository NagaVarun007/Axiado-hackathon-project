import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json
import os

class EmailAlertSystem:
    def __init__(self, config_file="email_config.json"):
        self.config = self.load_config(config_file)
        self.setup_smtp()
    
    def load_config(self, config_file):
        """Load email configuration from file or create default."""
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                return json.load(f)
        else:
            # Create default configuration
            default_config = {
                "smtp": {
                    "server": "smtp.gmail.com",
                    "port": 587,
                    "username": "your-email@gmail.com",
                    "password": "your-app-password"
                },
                "recipients": ["admin@company.com"],
                "alerts": {
                    "anomaly": True,
                    "firmware_tamper": True,
                    "system_reboot": True,
                    "system_shutdown": True
                }
            }
            with open(config_file, 'w') as f:
                json.dump(default_config, f, indent=2)
            print(f"Created default email config: {config_file}")
            print("Please update the configuration with your email settings.")
            return default_config
    
    def is_configured(self):
        """Check if email system is properly configured."""
        try:
            # Check if we have valid SMTP settings
            if (self.config["smtp"]["username"] == "your-email@gmail.com" or 
                self.config["smtp"]["password"] == "your-app-password"):
                return False
            return True
        except (KeyError, AttributeError):
            return False
    
    def setup_smtp(self):
        """Setup SMTP connection."""
        try:
            self.smtp_server = self.config["smtp"]["server"]
            self.smtp_port = self.config["smtp"]["port"]
            self.username = self.config["smtp"]["username"]
            self.password = self.config["smtp"]["password"]
        except KeyError as e:
            print(f"Missing email configuration: {e}")
            print("Please update email_config.json with your SMTP settings.")
    
    def create_html_template(self, alert_type, details):
        """Create HTML email template."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if alert_type == "anomaly":
            subject = "🚨 BMC Anomaly Detected"
            color = "#dc3545"
            icon = "🚨"
            title = "AI-Powered BMC Anomaly Detection Alert"
        elif alert_type == "firmware_tamper":
            subject = "⚠️ Firmware Tampering Detected"
            color = "#fd7e14"
            icon = "⚠️"
            title = "BMC Firmware Integrity Alert"
        elif alert_type == "system_reboot":
            subject = "🔄 System Reboot Initiated"
            color = "#007bff"
            icon = "🔄"
            title = "BMC Recovery Action Alert"
        elif alert_type == "system_shutdown":
            subject = "⏹️ System Shutdown Initiated"
            color = "#6c757d"
            icon = "⏹️"
            title = "BMC Emergency Shutdown Alert"
        else:
            subject = "📢 BMC System Alert"
            color = "#28a745"
            icon = "📢"
            title = "BMC System Notification"
        
        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>{subject}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f8f9fa; }}
                .container {{ max-width: 600px; margin: 0 auto; background-color: white; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
                .header {{ background-color: {color}; color: white; padding: 20px; border-radius: 10px 10px 0 0; text-align: center; }}
                .content {{ padding: 20px; }}
                .alert-box {{ background-color: #fff3cd; border: 1px solid #ffeaa7; border-radius: 5px; padding: 15px; margin: 15px 0; }}
                .details {{ background-color: #f8f9fa; border-radius: 5px; padding: 15px; margin: 15px 0; }}
                .footer {{ background-color: #f8f9fa; padding: 15px; text-align: center; border-radius: 0 0 10px 10px; font-size: 12px; color: #6c757d; }}
                .metric {{ display: inline-block; margin: 10px; padding: 10px; background-color: #e9ecef; border-radius: 5px; }}
                .status {{ font-weight: bold; }}
                .timestamp {{ color: #6c757d; font-size: 14px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>{icon} {title}</h1>
                    <p class="timestamp">Alert Time: {timestamp}</p>
                </div>
                
                <div class="content">
                    <div class="alert-box">
                        <h3>Alert Details:</h3>
                        <p><strong>Type:</strong> {alert_type.replace('_', ' ').title()}</p>
                        <p><strong>Severity:</strong> {'High' if alert_type in ['anomaly', 'firmware_tamper'] else 'Medium'}</p>
                    </div>
                    
                    <div class="details">
                        <h3>System Information:</h3>
                        {details}
                    </div>
                    
                    <div class="details">
                        <h3>Recommended Actions:</h3>
                        {self.get_recommended_actions(alert_type)}
                    </div>
                </div>
                
                <div class="footer">
                    <p>This alert was generated by the AI-Powered BMC Intrusion Detection System</p>
                    <p>For support, contact your system administrator</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        return subject, html_template
    
    def get_recommended_actions(self, alert_type):
        """Get recommended actions based on alert type."""
        if alert_type == "anomaly":
            return """
            <ul>
                <li>Review system logs for suspicious activity</li>
                <li>Check for unauthorized access attempts</li>
                <li>Monitor system performance closely</li>
                <li>Consider initiating incident response procedures</li>
            </ul>
            """
        elif alert_type == "firmware_tamper":
            return """
            <ul>
                <li>Immediately isolate the affected system</li>
                <li>Contact security team for forensic analysis</li>
                <li>Restore firmware from known good backup</li>
                <li>Investigate root cause of tampering</li>
            </ul>
            """
        elif alert_type == "system_reboot":
            return """
            <ul>
                <li>Monitor system during reboot process</li>
                <li>Verify all services restart properly</li>
                <li>Check system logs after reboot</li>
                <li>Confirm anomaly has been resolved</li>
            </ul>
            """
        elif alert_type == "system_shutdown":
            return """
            <ul>
                <li>Ensure graceful shutdown completed</li>
                <li>Investigate cause of firmware tampering</li>
                <li>Prepare for system restoration</li>
                <li>Update incident response documentation</li>
            </ul>
            """
        else:
            return """
            <ul>
                <li>Review system status</li>
                <li>Check BMC logs</li>
                <li>Contact system administrator if needed</li>
            </ul>
            """
    
    def send_alert(self, alert_type, details, recipients=None):
        """Send email alert."""
        if not self.config["alerts"].get(alert_type, True):
            print(f"Alert type '{alert_type}' is disabled in configuration.")
            return False
        
        if recipients is None:
            recipients = self.config["recipients"]
        
        try:
            subject, html_content = self.create_html_template(alert_type, details)
            
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.username
            message["To"] = ", ".join(recipients)
            
            # Add HTML content
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=ssl.create_default_context())
                server.login(self.username, self.password)
                server.send_message(message)
            
            print(f"✅ Alert sent successfully: {alert_type}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to send alert: {e}")
            return False
    
    def send_anomaly_alert(self, features, telemetry, system_status):
        """Send anomaly detection alert."""
        details = f"""
        <div class="metric">
            <strong>ML Features:</strong><br>
            Normalized Temp: {features[0]:.3f}<br>
            Flash Write: {features[1]}<br>
            Beacon Flag: {features[2]}
        </div>
        <div class="metric">
            <strong>Telemetry:</strong><br>
            CPU Temp: {telemetry.get('cpu_temp', 'N/A')}°C<br>
            Flash Write: {telemetry.get('flash_write', 'N/A')}
        </div>
        <div class="metric">
            <strong>System Status:</strong><br>
            Power State: {system_status.get('power_state', 'Unknown')}<br>
            Health: {system_status.get('health', 'Unknown')}
        </div>
        """
        return self.send_alert("anomaly", details)
    
    def send_firmware_alert(self, expected_hash, current_hash):
        """Send firmware tampering alert."""
        details = f"""
        <div class="metric">
            <strong>Firmware Integrity Check Failed</strong><br>
            Expected Hash: {expected_hash[:16]}...<br>
            Current Hash: {current_hash[:16]}...
        </div>
        <div class="metric">
            <strong>Security Impact:</strong><br>
            • Potential malware injection<br>
            • Unauthorized modifications<br>
            • System compromise risk
        </div>
        """
        return self.send_alert("firmware_tamper", details)
    
    def send_reboot_alert(self, action_type):
        """Send system reboot alert."""
        details = f"""
        <div class="metric">
            <strong>Recovery Action Initiated</strong><br>
            Action: {action_type}<br>
            Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </div>
        <div class="metric">
            <strong>Recovery Process:</strong><br>
            • Anomaly detected<br>
            • Automatic reboot initiated<br>
            • System will restart in 15 seconds
        </div>
        """
        return self.send_alert("system_reboot", details)
    
    def send_shutdown_alert(self, action_type):
        """Send system shutdown alert."""
        details = f"""
        <div class="metric">
            <strong>Emergency Shutdown Initiated</strong><br>
            Action: {action_type}<br>
            Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </div>
        <div class="metric">
            <strong>Security Response:</strong><br>
            • Firmware tampering detected<br>
            • Emergency shutdown initiated<br>
            • System isolation in progress
        </div>
        """
        return self.send_alert("system_shutdown", details)
    
    def send_test_alert(self):
        """Send a test email alert."""
        details = f"""
        <div class="metric">
            <strong>Test Alert</strong><br>
            This is a test email from the BMC Security System<br>
            Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </div>
        <div class="metric">
            <strong>System Status:</strong><br>
            • Email alerts are working<br>
            • BMC monitoring is active<br>
            • All systems operational
        </div>
        """
        return self.send_alert("test", details)

# Test function
if __name__ == "__main__":
    alert_system = EmailAlertSystem()
    
    # Test anomaly alert
    test_features = [0.8, 1, 1]
    test_telemetry = {"cpu_temp": 85.5, "flash_write": 1}
    test_status = {"power_state": "On", "health": "Warning"}
    
    alert_system.send_anomaly_alert(test_features, test_telemetry, test_status) 