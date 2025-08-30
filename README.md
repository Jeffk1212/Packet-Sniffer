# Python Packet Sniffer

## Overview
This project is a simple packet sniffer built in Python using the [Scapy](https://scapy.net/) library.  
It was developed as a practical exercise in **computer networking**, **protocol analysis**, and **cybersecurity awareness**.

The tool captures packets from a specified network interface, parses IP and TCP headers, and provides human-readable insights into network traffic.  
It is intended for **educational use**, to sharpen understanding of how data moves across networks.

---

## Features
- Capture packets in real time on a chosen interface  
- Extract source and destination IP addresses  
- Parse TCP headers (flags, source/destination ports)  
- Map common protocol numbers to human-readable names (ICMP, UDP, IGMP, etc.)  
- Provide a foundation for further exploration of networking and security concepts  

---

## Why This Project Matters
Packet sniffing is a foundational skill in **network engineering** and **cybersecurity**.  
By creating a sniffer from scratch, I developed:
- A deeper understanding of IP and TCP headers  
- Insights into how different protocols interact  
- Practical experience with Python-based networking tools  
- Awareness of the ethical considerations surrounding traffic analysis  

This project demonstrates not only programming ability, but also an understanding of the **responsibility** that comes with such tools.  

---

## Requirements
- Python 3.8+  
- Scapy (`pip install scapy`)  

---

## Usage
```python
from sniffer import PacketSniffer

sniffer = PacketSniffer("Wi-Fi")   # Replace with your interface (e.g., "wlan0", "eth0")
sniffer.capture(count=0)           # 0 = run indefinitely
