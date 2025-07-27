#  AI-Powered BMC Intrusion Detection System

*Youtube Video Link:* https://youtu.be/AMkk5THaHMM

## 🎯 Project Overview

An advanced **AI-powered Baseboard Management Controller (BMC) intrusion detection system** that combines machine learning, blockchain technology, and real-time monitoring to protect server infrastructure from sophisticated cyber threats.

## 🏆 Key Features

### 🤖 **AI-Powered Detection**
- **Isolation Forest ML Model**: Detects anomalies in BMC telemetry data
- **Real-time Monitoring**: Continuous monitoring of CPU temperature, flash writes, and network events
- **Behavioral Analytics**: Advanced pattern recognition for threat detection

### 🔗 **Blockchain Firmware Integrity**
- **Tamperproof Verification**: Blockchain-based firmware integrity checking
- **Supply Chain Security**: End-to-end firmware verification
- **Real-time Updates**: Dynamic blockchain metrics and live activity monitoring

### 🚨 **Advanced Security Features**
- **Email Alert System**: Automated notifications for security incidents
- **AI Agent Activities**: Real-time agent monitoring and response simulation
- **Threat Intelligence**: Dynamic threat intelligence dashboard
- **Redfish API Integration**: Direct BMC communication for system control

### 📊 **Comprehensive Dashboard**
- **Real-time Metrics**: Live system performance and security metrics
- **Interactive Controls**: Manual system restart and shutdown capabilities
- **Dynamic Visualizations**: Real-time charts and status indicators
- **Agent Activity Timeline**: Live AI agent actions and responses

## 🚀 Quick Start

### Prerequisites
```bash
# Install Python dependencies
pip install -r requirements.txt

# Install Docker (for BMC simulation)
# Download Docker Desktop from https://www.docker.com/products/docker-desktop
```

### Running the System
```bash
# Start the dashboard
streamlit run dashboard.py

# Access the dashboard at http://localhost:8501
```

## 📁 Project Structure

```
SVD/
├── dashboard.py              # Main Streamlit dashboard application
├── blockchain_firmware.py    # Blockchain firmware integrity system
├── email_alerts.py          # Email notification system
├── ml_model.py              # Machine learning anomaly detection
├── feature_extraction.py    # Feature extraction for ML model
├── firmware_check.py        # Firmware integrity checking
├── mock_data.py             # Simulated BMC telemetry data
├── check_redfish.py         # Redfish API connectivity testing
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .gitignore              # Git ignore rules
└── Documentation/
    ├── FINAL_PROJECT_SUMMARY.md    # Complete project overview
    ├── AXIADO_BUSINESS_CASE.md     # Business case analysis
    ├── PROJECT_SUMMARY.md          # Technical summary
    ├── DEPLOYMENT_GUIDE.md         # Production deployment guide
    └── EMAIL_SETUP.md              # Email configuration guide
```

## 🔧 Core Components

### 1. **AI Anomaly Detection**
- **Model**: Isolation Forest algorithm for unsupervised anomaly detection
- **Features**: CPU temperature, flash write patterns, network events
- **Training**: Automatic model training with simulated data
- **Persistence**: Model saved as `iforest.joblib`

### 2. **Blockchain Firmware Security**
- **Verification**: SHA-256 hash verification against blockchain
- **Supply Chain**: End-to-end firmware integrity checking
- **Real-time**: Dynamic blockchain metrics and live updates
- **Tampering Detection**: Immediate detection of firmware modifications

### 3. **Email Alert System**
- **SMTP Integration**: Configurable email notifications
- **HTML Templates**: Professional alert formatting
- **Multiple Triggers**: Anomaly detection, firmware tampering, system events
- **Security**: Encrypted credentials in `email_config.json`

### 4. **Redfish API Integration**
- **BMC Communication**: Direct communication with BMC via Redfish
- **System Control**: Force restart and graceful shutdown capabilities
- **Dynamic Discovery**: Automatic system URI discovery
- **Real-time Status**: Live power state and health monitoring

## 🎮 Dashboard Features

### **Main Dashboard**
- **System Status**: Real-time BMC health and power state
- **Anomaly Detection**: Live ML model predictions
- **Firmware Integrity**: Blockchain verification status
- **Performance Metrics**: CPU, memory, disk, and network monitoring

### **Blockchain Section**
- **Live Metrics**: Dynamic blockchain statistics
- **Real-time Events**: Live blockchain activity timeline
- **Interactive Controls**: Register firmware and simulate attacks
- **Status Indicators**: Secure vs compromised state visualization

### **AI Agent Activity**
- **Agent Status**: Real-time agent monitoring
- **Activity Timeline**: Live agent actions and responses
- **Notifications**: Real-time agent notifications
- **Interactive Controls**: Manual agent simulation

### **Threat Intelligence**
- **Dynamic Threats**: Real-time threat intelligence updates
- **Alert History**: Historical security alerts
- **System Logs**: Live system activity logs
- **Performance Charts**: Interactive security metrics

## 🔐 Security Features

### **Multi-Layer Protection**
1. **ML Anomaly Detection**: AI-powered threat detection
2. **Blockchain Verification**: Tamperproof firmware integrity
3. **Email Alerts**: Immediate security notifications
4. **Agent Response**: Automated threat response simulation

### **Real-time Monitoring**
- **Telemetry Analysis**: Continuous BMC data monitoring
- **Network Event Detection**: Beacon communication detection
- **Firmware Integrity**: Blockchain-based verification
- **System Health**: Comprehensive health monitoring

## 📈 Business Value

### **Enterprise Benefits**
- **Cost Savings**: Prevent expensive security breaches
- **Compliance**: Meet regulatory security requirements
- **Operational Efficiency**: Automated threat detection and response
- **Risk Mitigation**: Proactive security monitoring

### **Technical Advantages**
- **Scalability**: Cloud-ready architecture
- **Reliability**: Robust error handling and fallbacks
- **Maintainability**: Modular, well-documented code
- **Extensibility**: Easy to add new security features

## 🛠️ Configuration

### **Email Setup**
1. Copy `email_config.json.example` to `email_config.json`
2. Configure SMTP settings (Gmail, Outlook, etc.)
3. Set up App Passwords for Gmail
4. Test email functionality

### **BMC Configuration**
1. Ensure BMC is accessible via Redfish API
2. Configure authentication credentials
3. Test connectivity with `check_redfish.py`
4. Verify system URI discovery

### **Model Training**
1. Run `ml_model.py` to train the anomaly detection model
2. Model will be saved as `iforest.joblib`
3. Retrain periodically with new data

## 🚀 Deployment

### **Development**
```bash
# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run dashboard.py
```

### **Production**
1. Follow `DEPLOYMENT_GUIDE.md` for production setup
2. Configure email alerts and BMC credentials
3. Set up monitoring and logging
4. Deploy to cloud infrastructure

## 👥 Team Information

**Team Size**: 3 members  
**Project Type**: AI-Powered Security System  
**Technology Stack**: Python, Streamlit, Machine Learning, Blockchain  
**Domain**: Cybersecurity, BMC Security, AI/ML

## 📚 Documentation

- **`FINAL_PROJECT_SUMMARY.md`**: Complete project overview and achievements
- **`AXIADO_BUSINESS_CASE.md`**: Business case and ROI analysis
- **`PROJECT_SUMMARY.md`**: Technical implementation details
- **`DEPLOYMENT_GUIDE.md`**: Production deployment instructions
- **`EMAIL_SETUP.md`**: Email configuration guide

## 🔄 Version Control

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: AI-Powered BMC Intrusion Detection System"

# Add remote repository
git remote add origin <your-github-repo-url>

# Push to GitHub
git push -u origin main
```

## 📞 Support

For questions or issues:
1. Check the documentation files
2. Review the deployment guide
3. Test individual components
4. Check logs for error messages

## 👥 Team Contributions

### **Sandeep: Core AI System Components** 🤖
**Files Responsible For:**
- `ml_model.py` - Isolation Forest ML model for anomaly detection
- `feature_extraction.py` - Feature extraction from BMC telemetry data
- `mock_data.py` - Simulated BMC telemetry and network event generation
- `check_redfish.py` - Redfish API connectivity and system discovery
- `requirements.txt` - Python dependencies management

**Key Contributions:**
✅ **Machine Learning Model**: Implemented Isolation Forest algorithm for unsupervised anomaly detection  
✅ **Feature Engineering**: Created feature extraction pipeline for BMC telemetry data  
✅ **Data Simulation**: Built realistic mock data generation for testing  
✅ **API Integration**: Developed Redfish API connectivity for BMC communication  
✅ **Core System**: Established the foundation for AI-powered detection

### **Varun: Blockchain & Security** 🔗
**Files Responsible For:**
- `blockchain_firmware.py` - Blockchain-based firmware integrity system
- `firmware_check.py` - Firmware hash verification and tampering detection
- `firmware_blockchain.json` - Blockchain data storage
- `FINAL_PROJECT_SUMMARY.md` - Complete project documentation
- `PROJECT_SUMMARY.md` - Technical project summary

**Key Contributions:**
✅ **Blockchain Implementation**: Built tamperproof blockchain for firmware verification  
✅ **Supply Chain Security**: Implemented end-to-end firmware integrity checking  
✅ **Real-time Verification**: Created dynamic blockchain metrics and live updates  
✅ **Tampering Detection**: Developed immediate firmware modification detection  
✅ **Documentation**: Comprehensive project documentation and summaries

### **Dilip: Dashboard & UI** 🎨
**Files Responsible For:**
- `dashboard.py` - Main Streamlit dashboard with all UI components
- `email_alerts.py` - Email notification system with HTML templates
- `email_config.json` - Email configuration settings
- `EMAIL_SETUP.md` - Detailed email setup guide
- `DEPLOYMENT_GUIDE.md` - Production deployment instructions
- `.gitignore` - Git ignore rules

**Key Contributions:**
✅ **Streamlit Dashboard**: Built comprehensive real-time monitoring interface  
✅ **Email Alert System**: Implemented professional HTML email notifications  
✅ **User Interface**: Created intuitive controls and visualizations  
✅ **Configuration Management**: Developed email and deployment guides  
✅ **User Experience**: Designed responsive and interactive dashboard features

**Built with ❤️ by Team SVD**  
*Advanced AI-Powered BMC Security System*
