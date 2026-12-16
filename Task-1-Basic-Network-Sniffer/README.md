# Basic Network Sniffer

## 1. Project Overview

The Basic Network Sniffer is a Python-based network monitoring tool developed using the Scapy library.

It captures and analyses IPv4 network packets and displays useful information such as source IP addresses, destination IP addresses, protocols, port numbers and packet lengths.

The project also provides protocol filtering, packet statistics and automatic logging of captured packet information.

## 2. Objectives

- Understand how data travels through a network.
- Capture network traffic using Python.
- Analyse different network protocols.
- Identify source and destination IP addresses.
- Understand packet structure and payload information.
- Maintain logs of captured packets.

## 3. Technologies Used

- Python
- Scapy
- Npcap
- Visual Studio Code
- Windows 11

## 4. Features

1. **Packet Capturing:** Captures IPv4 network packets.
2. **IP Address Extraction:** Displays source and destination IP addresses.
3. **Protocol Identification:** Identifies TCP, UDP, ICMP and other IPv4 protocols.
4. **Port Information:** Displays source and destination ports for TCP and UDP.
5. **Packet Length:** Displays the size of captured packets.
6. **Payload Preview:** Displays a limited hexadecimal preview of available payload data.
7. **Protocol Filtering:** Allows users to capture all IPv4 packets or filter TCP, UDP and ICMP packets.
8. **Packet Statistics:** Displays the total number of captured packets for each protocol.
9. **Packet Logging:** Automatically saves packet information in a text file.

## 5. Project Structure

Basic_Network_Sniffer/

- network_sniffer.py
- packet_logs.txt
- README.md

## 6. Installation

Install Python and Npcap on Windows.

Install Scapy using:
python -m pip install scapy


## 7. How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python network_sniffer.py
```

4. Select the desired protocol:

   - 1: All IPv4 Packets
   - 2: TCP Packets
   - 3: UDP Packets
   - 4: ICMP Packets

5. The program captures up to 20 packets or runs for a maximum of 30 seconds.
6. View the packet information in the terminal.
7. Open packet_logs.txt to view saved packet records.

Administrator privileges may be required for packet capturing on Windows.

## 8. Output

The program displays:

- Source IP address
- Destination IP address
- Protocol
- Source and destination ports
- Packet length
- Payload size and limited payload preview
- Packet statistics

Captured packet summaries are automatically stored in packet_logs.txt.

## 9. Learning Outcomes

- Understanding network packet structures.
- Learning TCP, UDP and ICMP protocols.
- Practical experience with Python networking.
- Understanding packet capturing and analysis.
- Learning basic network monitoring concepts.

## 10. Safety and Limitations

This project is intended for educational use and authorized network analysis.

The current implementation captures IPv4 packets only. It does not capture every network frame or IPv6 traffic. Payload previews are displayed in the terminal but are not stored in the log file.

Only capture network traffic that you own or have explicit permission to inspect.

## 11. Conclusion

The Basic Network Sniffer demonstrates how Python and Scapy can be used to capture, analyse and monitor network packets.

It provides practical exposure to networking concepts and fundamental cybersecurity techniques.
