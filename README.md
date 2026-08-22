# 🛡️ CyberShield

## AI-Powered Network Intrusion Detection System

CyberShield is an **AI-powered Network Intrusion Detection System (NIDS)** designed to monitor live network traffic and identify potentially malicious network activity.

The system uses a **Random Forest Machine Learning model** trained on the **NSL-KDD dataset** to classify network traffic as either **NORMAL** or **ATTACK**.

CyberShield also provides a **real-time security dashboard** where network flows, attack probabilities, traffic statistics, and security alerts can be monitored.

---

## 🚀 Project Overview

In today's digital world, networks continuously generate a large amount of traffic. Among this traffic, some connections may represent suspicious or malicious activities such as scanning, denial-of-service attempts, unauthorized access, or other network attacks.

Manually monitoring thousands of network connections is difficult.

CyberShield solves this problem by:

* Capturing live network traffic
* Converting packets into network-flow information
* Extracting relevant network features
* Sending the features to a trained Machine Learning model
* Predicting whether traffic is NORMAL or an ATTACK
* Calculating attack probability
* Displaying results on a real-time dashboard
* Generating security alerts for suspicious traffic

---

## 🎯 Objectives

The main objectives of CyberShield are:

1. Detect suspicious network traffic automatically.
2. Use Machine Learning for network intrusion detection.
3. Monitor live network traffic in real time.
4. Provide an easy-to-understand security dashboard.
5. Display attack probability for detected traffic.
6. Generate security alerts when suspicious traffic is detected.
7. Demonstrate how AI can be applied to real-world cybersecurity.

---

## 🧠 Machine Learning Model

CyberShield uses a:

**Random Forest Classifier**

Random Forest is an ensemble Machine Learning algorithm that combines multiple decision trees to make a final prediction.

Instead of depending on a single decision tree, Random Forest uses many trees and combines their results.

This makes it suitable for classification problems such as network intrusion detection.

### Model Information

| Parameter              | Value                 |
| ---------------------- | --------------------- |
| Machine Learning Model | Random Forest         |
| Dataset                | NSL-KDD               |
| Number of Features     | 122                   |
| Training Records       | 125,973               |
| Classification         | NORMAL / ATTACK       |
| Prediction Type        | Binary Classification |

---

## 📚 Dataset

CyberShield uses the **NSL-KDD dataset** for Machine Learning training.

NSL-KDD is a well-known dataset used for research and educational purposes in the field of network intrusion detection.

The dataset contains network traffic records representing both normal and malicious activities.

The model learns patterns from these records and uses those learned patterns to classify new network traffic.

### Dataset Categories

The traffic can broadly be classified into:

* Normal traffic
* Denial of Service attacks
* Probe attacks
* Remote to Local attacks
* User to Root attacks

---

## 🔢 Feature Engineering

Network traffic contains different characteristics that can be used by a Machine Learning model.

CyberShield processes network traffic and converts it into a feature representation compatible with the trained model.

The project currently uses:

**122 features**

The feature verification performed by the live detection system confirms:

```text
Random Forest Model : LOADED
Model Features      : 122
Dataset Features    : 122
Feature Check       : PASSED
```

This ensures that the live traffic data has the same feature structure expected by the trained model.

---

## 🌐 Live Network Detection

One of the main features of CyberShield is **live network traffic monitoring**.

The live detection engine captures network traffic and generates network-flow information such as:

* Source IP address
* Destination IP address
* Protocol
* Source port
* Destination port
* Number of packets
* Number of bytes
* Flow duration

Example:

```text
------------------------------------
LIVE NETWORK FLOW
Source       : 10.225.178.112
Destination  : 148.113.9.56
Protocol     : TCP
Source Port  : 59063
Dest Port    : 443
Packets      : 33
Bytes        : 1807
Duration     : 242.25 seconds
------------------------------------

AI PREDICTION: NORMAL
Attack Probability: 21.0 %
------------------------------------
```

The system continuously processes network flows while it is running.

---

## 🤖 AI Prediction

For every detected network flow, CyberShield generates an AI prediction.

The prediction contains:

### NORMAL

The Machine Learning model considers the traffic to be normal.

Example:

```text
AI PREDICTION: NORMAL
Attack Probability: 15.0 %
```

### ATTACK

The Machine Learning model identifies the traffic as potentially malicious.

Example:

```text
AI PREDICTION: ATTACK
Attack Probability: 51.0 %
```

The dashboard records suspicious detections inside the **Security Alerts** section.

---

## 📊 Attack Probability

CyberShield also calculates an attack probability for network traffic.

This probability helps visualize how suspicious a particular flow is.

For example:

```text
Attack Probability: 1.0 %
```

indicates very low predicted attack probability.

Whereas:

```text
Attack Probability: 51.0 %
```

indicates that the model considers the traffic more suspicious.

The probability is displayed graphically in the dashboard through the **Threat Probability** chart.

---

## 🖥️ CyberShield Dashboard

CyberShield provides a web-based monitoring dashboard.

The dashboard displays important information about the current network activity.

### System Status

The dashboard shows:

* System status
* Total flows
* Normal traffic
* Threats detected

Example:

```text
SYSTEM STATUS      ONLINE
TOTAL FLOWS        13,968
NORMAL TRAFFIC     13,734
THREATS DETECTED   228
```

---

## 🤖 AI Detection Engine Dashboard

The dashboard displays information about the Machine Learning model:

```text
Model
Random Forest

Features
122

Training Records
125,973
```

This allows the user to understand which AI model is being used and how it was trained.

---

## 📈 Threat Probability

The Threat Probability graph shows the attack probability of network traffic over time.

It helps the user visually identify:

* Low-risk traffic
* Increasing suspicious activity
* High-risk traffic
* Changes in network behavior

---

## 📊 Traffic Distribution

CyberShield also provides a Traffic Distribution chart.

It compares:

* Normal traffic
* Attack traffic

This gives the user a quick overview of the overall network security situation.

---

## 🔍 Latest AI Detections

The dashboard maintains a table of recently analyzed network flows.

The table can contain information such as:

* Time
* Source IP
* Destination IP
* Protocol
* Source port
* Destination port
* Packets
* Bytes
* Prediction
* Attack probability

Example:

```text
Time
Source
Destination
Protocol
Source Port
Destination Port
Packets
Bytes
Prediction
Attack Probability
```

---

## 🚨 Security Alerts

When the AI model predicts suspicious network activity, the dashboard displays it under:

**Security Alerts**

Example:

```text
Prediction: ATTACK
Attack Probability: 51%
Protocol: ICMP
```

This allows a security analyst to quickly focus on potentially dangerous traffic.

---

## ⚙️ Technologies Used

CyberShield combines multiple technologies.

### 1. Python

Python is the main programming language used to build the project.

It is used for:

* Machine Learning
* Network packet processing
* Data processing
* Feature extraction
* Live detection
* Dashboard integration

### 2. Scikit-learn

Scikit-learn is used for Machine Learning.

The project uses it to:

* Train the Random Forest model
* Perform classification
* Generate predictions
* Calculate prediction probabilities

### 3. Pandas

Pandas is used for:

* Dataset processing
* Data manipulation
* Feature preparation
* Managing detection results

### 4. NumPy

NumPy is used for numerical operations and preparing data for Machine Learning.

### 5. Scapy

Scapy is used for network packet capture and packet-level network analysis.

It allows CyberShield to observe live network traffic and extract information from packets.

### 6. Streamlit

Streamlit is used to create the CyberShield web dashboard.

It provides the interface for displaying:

* System status
* Network flows
* Threat probability
* Traffic distribution
* AI detections
* Security alerts

### 7. Npcap

Npcap provides packet capture support on Windows.

It allows applications such as Scapy to access network packets from the Windows network interface.

Without a packet capture provider, live packet monitoring may not work correctly.

### 8. NSL-KDD

NSL-KDD is the dataset used for training and evaluating the intrusion detection model.

---

## 🔄 How CyberShield Works

The complete workflow can be understood in simple steps:

```text
Network Traffic
       ↓
Packet Capture
       ↓
Flow Generation
       ↓
Feature Extraction
       ↓
122 Network Features
       ↓
Random Forest Model
       ↓
AI Prediction
       ↓
NORMAL / ATTACK
       ↓
Attack Probability
       ↓
Security Dashboard
       ↓
Security Alert
```

---

## 🔬 Real-Time Detection Process

When CyberShield is started, the system begins listening for network traffic.

For example:

```text
Listening for live traffic...
Press CTRL+C to stop.
```

When traffic is detected:

```text
Source       : 10.225.178.112
Destination  : 10.225.178.86
Protocol     : UDP
Source Port  : 56996
Dest Port    : 53
Packets      : 1
Bytes        : 79
Duration     : 0.0 seconds
```

The system extracts the required features and sends them to the Random Forest model.

The model then generates:

```text
AI PREDICTION: NORMAL
Attack Probability: 1.0 %
```

The result is also reflected on the dashboard.

---

## 💻 Running the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/Krisha933/CyberShield_Ai.git
```

```bash
cd CyberShield_Ai
```

---

### Step 2: Install Required Python Packages

Install the required dependencies using:

```bash
pip install -r requirements.txt
```

If a requirements file is not available, the main packages used by the project include:

```bash
pip install pandas numpy scikit-learn scapy streamlit joblib
```

---

### Step 3: Install Npcap on Windows

For live packet capture on Windows, install Npcap.

During installation, enable the option that allows Npcap to work with WinPcap-compatible applications if required by the packet-capture setup.

After installation, restart the terminal if necessary.

---

### Step 4: Run Live Detection

Open Command Prompt and go to the live detection directory:

```bash
cd C:\Users\Asus\desktop\CyberShield\live_detection
```

Run:

```bash
python live_flow_detection.py
```

You should see:

```text
CyberShield Live AI Detection
Random Forest Model : LOADED
Model Features      : 122
Dataset Features    : 122
Feature Check       : PASSED
Listening for live traffic...
```

This means the live AI detection engine is running.

---

## 🌐 Running the Dashboard

Open another Command Prompt window.

Do not stop the live detection process.

Go to the CyberShield project folder:

```bash
cd C:\Users\Asus\desktop\CyberShield
```

Then start the Streamlit dashboard using the dashboard Python file from the project.

For example:

```bash
streamlit run app.py
```

Streamlit will provide a local address similar to:

```text
http://localhost:8501
```

Open this address in your browser.

> Note: The exact dashboard filename depends on the file structure of the project.

---

## 🧪 Example Detection

A normal DNS request may look like:

```text
Source       : 10.225.178.112
Destination  : 10.225.178.86
Protocol     : UDP
Source Port  : 56996
Dest Port    : 53
Packets      : 1
Bytes        : 79

AI PREDICTION: NORMAL
Attack Probability: 1.0 %
```

A suspicious flow may appear in the Security Alerts section:

```text
Source       : 10.225.178.59
Destination  : 239.255.102.18
Protocol     : ICMP

AI PREDICTION: ATTACK
Attack Probability: 51.0 %
```

---

## 🌍 Real-Life Applications

CyberShield demonstrates concepts that can be useful in real-world cybersecurity environments.

### 🏢 Corporate Networks

Organizations can use network monitoring systems to identify unusual traffic inside their infrastructure.

### 🏫 Educational Institutions

Schools and colleges can monitor network traffic and demonstrate cybersecurity concepts to students.

### 🏦 Financial Organizations

Banks and financial organizations need continuous network monitoring to detect suspicious activity.

### ☁️ Cloud Infrastructure

Cloud environments generate huge amounts of network traffic. AI-based monitoring can help security teams identify unusual behavior.

### 🛡️ Security Operations Centers

A Security Operations Center, or SOC, continuously monitors security events.

CyberShield's dashboard is designed to demonstrate a simplified SOC-style monitoring environment.

### 🔎 Network Administrators

Network administrators can use similar systems to understand traffic patterns and identify unusual network behavior.

---

## ⭐ Key Features

* Real-time network traffic monitoring
* AI-based intrusion detection
* Random Forest classification
* 122 network features
* NSL-KDD-based training
* Attack probability calculation
* Normal vs Attack classification
* Real-time traffic statistics
* Threat Probability visualization
* Traffic Distribution visualization
* Latest AI detections
* Security Alerts
* Streamlit web dashboard
* Windows packet capture support using Npcap

---

## 📌 Project Advantages

### Automation

The system automatically analyzes network traffic instead of requiring manual inspection of every packet.

### Real-Time Monitoring

Network traffic can be monitored while the system is running.

### AI-Based Detection

Machine Learning is used to identify patterns associated with network attacks.

### Visual Dashboard

The dashboard makes complex network information easier to understand.

### Probability-Based Analysis

Instead of only showing a classification, the system also displays an attack probability.

---

## ⚠️ Limitations

CyberShield is primarily an educational and research-oriented intrusion detection project.

The system should not be considered a replacement for a complete enterprise-grade Security Operations Center.

Important limitations include:

* ML predictions depend on the quality of the training dataset.
* NSL-KDD is an established benchmark dataset but does not represent every modern network attack.
* False positives and false negatives are possible.
* Attack probability should be treated as a model output, not absolute proof of an attack.
* Network traffic characteristics can change over time.
* Production environments require additional security controls and monitoring mechanisms.

---

## 🔮 Future Improvements

Possible future improvements include:

* Deep Learning-based detection
* Real-time email or SMS alerts
* IP reputation checking
* GeoIP visualization
* Attack-type classification
* Automated threat response
* Firewall integration
* Historical analytics
* User authentication
* Database-backed event storage
* Advanced SOC dashboard
* Docker deployment
* Cloud deployment
* Model retraining with modern datasets
* Explainable AI for understanding why traffic was classified as an attack

---

## 📁 Project Structure

A typical CyberShield structure can look like:

```text
CyberShield_Ai/
│
├── live_detection/
│   ├── live_flow_detection.py
│   └── ...
│
├── model/
│   └── Random Forest model files
│
├── dataset/
│   └── NSL-KDD dataset files
│
├── dashboard/
│   └── Streamlit dashboard files
│
├── requirements.txt
├── README.md
└── ...
```

The exact structure may vary depending on the current project files.

---

## 📊 Example Dashboard Metrics

CyberShield can display real-time metrics such as:

```text
SYSTEM STATUS
● ONLINE

TOTAL FLOWS
13,968

NORMAL TRAFFIC
13,734

THREATS DETECTED
228

AVERAGE ATTACK PROBABILITY
23.36%

TOTAL TRAFFIC
630,577,914 bytes
```

These values change as the live detection system processes network traffic.

---

## 🔐 Security Notice

CyberShield should only be used on networks and systems where you have permission to monitor traffic.

Do not use packet capture or network monitoring against systems or networks without proper authorization.

This project is intended for:

* Educational purposes
* Cybersecurity research
* Network monitoring experiments
* Machine Learning demonstrations
* Authorized security testing

---

## 🎓 Academic / Educational Purpose

This project demonstrates the integration of:

```text
Cybersecurity
      +
Machine Learning
      +
Network Monitoring
      +
Data Science
      +
Web Dashboard
```

It shows how Machine Learning can be applied to network intrusion detection and how live network information can be presented through a monitoring dashboard.

---

## 👩‍💻 Author

**Krisha933**

GitHub:

https://github.com/Krisha933

Project:

https://github.com/Krisha933/CyberShield_Ai

---

## 📜 License

This project can be used for educational and research purposes.

Add an appropriate open-source license to the repository if you want to officially define how others may use, modify, and distribute the project.

---

## ⭐ Conclusion

CyberShield is an AI-powered Network Intrusion Detection System that combines **Machine Learning, live network traffic analysis, packet capture, and a real-time dashboard**.

The project demonstrates how a trained **Random Forest model** can analyze network-flow features and classify traffic as **NORMAL or ATTACK**, while the Streamlit dashboard provides a visual overview of network activity and security alerts.

CyberShield provides a practical demonstration of how AI can support modern cybersecurity monitoring and intrusion detection.

---

# 🛡️ CyberShield

### AI-Powered Network Security Operations Center

**Random Forest • 122 Features • NSL-KDD • Live Network Detection • Streamlit Dashboard**
