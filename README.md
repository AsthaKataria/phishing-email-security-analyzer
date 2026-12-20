# 🛡️ Phishing Email Detection & Email Security Analyzer

A Python and Streamlit-based cybersecurity application designed to identify potential phishing emails, analyse suspicious URLs, inspect email headers, and evaluate domain-level email authentication configurations.

The project demonstrates practical applications of Python in email security, phishing detection, and cybersecurity analysis.

## 🚀 Live Application

[Open Phishing Email Security Analyzer](https://phishing-email-security-analyzer-by-astha.streamlit.app/)

## 📌 Project Overview

Phishing is one of the most common cybersecurity threats. Attackers use deceptive emails to trick individuals into revealing sensitive information, clicking malicious links, or downloading harmful attachments.

This project provides a simple interface to analyse email content and identify potential phishing indicators.

It also includes domain-level email security analysis and raw email header inspection to provide additional information during email investigations.

## ✨ Key Features

### 1. Phishing Email Detection
- Analyses email content for suspicious keywords.
- Identifies urgency-based and potentially deceptive language.
- Extracts URLs and associated domains.
- Detects IP-based URLs.
- Identifies commonly used URL shortening services.
- Assigns a risk score.
- Classifies emails into Low, Medium, and High Risk categories.

### 2. Email Domain Security Analysis
Analyses publicly available DNS records to identify email authentication configurations.

Supported checks:

- **SPF:** Identifies published Sender Policy Framework records.
- **DMARC:** Checks published Domain-based Message Authentication, Reporting and Conformance records.
- **MX:** Retrieves the domain's mail exchange records.

### 3. Email Header Analysis
Accepts raw email headers and extracts:

- From
- Reply-To
- Return-Path
- Authentication-Results
- DKIM-Signature
- SPF authentication result
- DKIM authentication result
- DMARC authentication result

It also highlights potential inconsistencies between sender and reply-to addresses.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Regular Expressions | Pattern matching and URL extraction |
| dnspython | DNS record analysis |
| ipaddress | IP address validation |
| email.parser | Email header parsing |
| Git & GitHub | Version control and source code management |
| Streamlit Community Cloud | Application deployment |

## 🏗️ Project Structure

```text
phishing-email-security-analyzer/
│
├── app.py
├── phishing_detector.py
├── dns_analyzer.py
├── email_header_analyzer.py
├── requirements.txt
├── sample_emails.txt
├── .gitignore
└── README.md
```

### File Descriptions

**app.py**

Contains the Streamlit interface and integrates the different analysis modules.

**phishing_detector.py**

Analyses email content, extracts URLs and identifies suspicious indicators using predefined rules.

**dns_analyzer.py**

Retrieves SPF, DMARC and MX DNS records for a given domain.

**email_header_analyzer.py**

Parses raw email headers and extracts sender information and available authentication results.

**requirements.txt**

Contains the Python dependencies required to execute the application.

**sample_emails.txt**

Contains sample email content for testing and demonstration.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.9 or later
- pip
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/AsthaKataria/phishing-email-security-analyzer.git
```

### Step 2: Navigate to the project directory

```bash
cd phishing-email-security-analyzer
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔍 How It Works

The application provides three independent analysis modules.

1. The user submits email content for phishing analysis.
2. The phishing detection module examines the content and extracts suspicious indicators.
3. The DNS analysis module retrieves publicly available email authentication records.
4. The email header module parses raw email headers and extracts authentication-related information.
5. The application presents the findings through an interactive Streamlit interface.

## ⚠️ Limitations

- The current phishing detection mechanism is rule-based.
- Risk scores are heuristic indicators and not statistically calibrated probabilities.
- Legitimate emails may occasionally trigger suspicious indicators.
- Malicious emails may evade detection.
- DNS records indicate published configurations but do not independently establish whether an email is authentic.
- DKIM signature presence does not mean the signature has been cryptographically verified.
- Authentication results extracted from pasted headers are not independently verified by this application.

The application should be used for educational and preliminary analysis purposes, not as a replacement for enterprise-grade email security systems.

## 🔮 Future Enhancements

Planned improvements include:

- Advanced URL threat detection.
- Lookalike domain and domain impersonation detection.
- Improved sender identity analysis.
- Enhanced SPF, DKIM and DMARC evaluation.
- Threat intelligence integration.
- Secure input validation and error handling.
- Automated testing and security checks.
- Improved risk scoring and reporting.

## 🎯 Learning Outcomes

Through this project, I explored:

- Python-based cybersecurity applications.
- Phishing indicators and social engineering techniques.
- URL and domain analysis.
- DNS records and email authentication.
- Email header parsing.
- Modular Python application development.
- GitHub version control.
- Cloud application deployment.

## 👩‍💻 Author

**Astha Kataria**

B.Tech Computer Science / Information Technology

GitHub: [AsthaKataria](https://github.com/AsthaKataria)

## 📜 Disclaimer

This project is developed for educational and cybersecurity awareness purposes.

It does not guarantee the detection of all phishing emails or malicious URLs. Always verify suspicious communications through trusted channels and avoid opening unknown links or attachments.
