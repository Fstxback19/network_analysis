# Network Traffic Analyzer & Password Hashing Tool

## 📌 Description
This project is a simple cybersecurity utility written in Python that combines **basic network traffic analysis** with **secure password hashing and verification**.

The tool demonstrates practical skills in:
- Network packet inspection
- Working with low-level network data
- Secure password handling using cryptographic hashing

The project is intended for **educational purposes**, labs, and as a **portfolio example** for junior cybersecurity specialists.

---

## ⚙️ Features

### 🔹 Network Traffic Analysis
- Captures and analyzes network packets using **Scapy**
- Extracts:
  - Source IP address
  - Destination IP address
  - Network protocol
  - Source and destination MAC addresses
- Displays packet information in real time

### 🔹 Password Hashing & Verification
- Uses **SHA-256** (instead of insecure MD5)
- Hashes user-provided passwords
- Verifies password correctness by comparing hashes

---

## 🧰 Technologies Used
- Python 3
- Scapy
- hashlib
- Linux networking

---

## 📋 Requirements
- Python 3.8+
- Linux OS (recommended)
- Root privileges (for packet sniffing)

Install dependencies:
```bash
pip install scapy
