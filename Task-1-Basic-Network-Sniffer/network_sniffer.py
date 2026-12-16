# Import required libraries
from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw
from datetime import datetime


# ==========================================
# 1. PACKET STATISTICS
# ==========================================

total_packets = 0
tcp_count = 0
udp_count = 0
icmp_count = 0
other_count = 0


# ==========================================
# 2. SAVE PACKET INFORMATION
# ==========================================

def save_packet_log(source, destination, protocol,
                    length, source_port="-", destination_port="-"):

    # Get current date and time
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save information in a text file
    with open("packet_logs.txt", "a", encoding="utf-8") as file:

        file.write("\n========== PACKET LOG ==========\n")
        file.write(f"Time             : {current_time}\n")
        file.write(f"Source IP        : {source}\n")
        file.write(f"Destination IP   : {destination}\n")
        file.write(f"Protocol         : {protocol}\n")
        file.write(f"Source Port      : {source_port}\n")
        file.write(f"Destination Port : {destination_port}\n")
        file.write(f"Packet Length    : {length} bytes\n")
        file.write("===============================\n")


# ==========================================
# 3. PACKET ANALYSIS FUNCTION
# ==========================================

def analyse_packet(packet):

    global total_packets, tcp_count, udp_count
    global icmp_count, other_count

    total_packets += 1

    print("\n" + "=" * 50)
    print("             PACKET CAPTURED")
    print("=" * 50)

    # Check whether packet contains IP information
    if IP in packet:

        ip_layer = packet[IP]

        # Display IP addresses
        print("Source IP       :", ip_layer.src)
        print("Destination IP  :", ip_layer.dst)

        # Initialize protocol information
        protocol_name = "Other"
        source_port = "-"
        destination_port = "-"

        # Identify TCP packets
        if TCP in packet:

            tcp_count += 1
            protocol_name = "TCP"

            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

            print("Protocol        : TCP")
            print("Source Port     :", source_port)
            print("Destination Port:", destination_port)

        # Identify UDP packets
        elif UDP in packet:

            udp_count += 1
            protocol_name = "UDP"

            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

            print("Protocol        : UDP")
            print("Source Port     :", source_port)
            print("Destination Port:", destination_port)

        # Identify ICMP packets
        elif ICMP in packet:

            icmp_count += 1
            protocol_name = "ICMP"

            print("Protocol        : ICMP")

        # Identify other protocols
        else:

            other_count += 1

            print("Protocol        : Other")

        # Display packet size
        packet_length = len(packet)

        print("Packet Length   :", packet_length, "bytes")

        # Display limited payload information
        if Raw in packet:

            payload = bytes(packet[Raw].load)

            print("Payload Size    :", len(payload), "bytes")

            # Display first 8 bytes in hexadecimal
            print("Payload Preview :", payload[:8].hex(" "))

        else:

            print("Payload         : No raw payload available")

        # Save packet information
        save_packet_log(
            ip_layer.src,
            ip_layer.dst,
            protocol_name,
            packet_length,
            source_port,
            destination_port
        )


# ==========================================
# 4. MAIN SNIFFER FUNCTION
# ==========================================

def start_sniffer():

    global total_packets, tcp_count, udp_count
    global icmp_count, other_count

    # Reset statistics before each capture
    total_packets = 0
    tcp_count = 0
    udp_count = 0
    icmp_count = 0
    other_count = 0

    print("\n========================================")
    print("          BASIC NETWORK SNIFFER")
    print("========================================")

    # Display protocol filtering options
    print("\nChoose a protocol to capture:")

    print("1. All IPv4 Packets")
    print("2. TCP Packets")
    print("3. UDP Packets")
    print("4. ICMP Packets")

    choice = input("\nEnter your choice (1-4): ")

    # Select packet filter
    if choice == "1":
        packet_filter = "ip"

    elif choice == "2":
        packet_filter = "tcp"

    elif choice == "3":
        packet_filter = "udp"

    elif choice == "4":
        packet_filter = "icmp"

    else:
        print("\nInvalid choice! Select between 1 and 4.")
        return

    print("\nStarting packet capture...")
    print("Maximum Packets: 20")
    print("Timeout: 30 seconds")

    print("\nPacket information will be saved in packet_logs.txt")

    # Capture network packets
    sniff(
        filter=packet_filter,
        prn=analyse_packet,
        count=20,
        timeout=30,
        store=False
    )

    # Display packet statistics
    print("\n========== PACKET STATISTICS ==========")

    print("Total Packets :", total_packets)
    print("TCP Packets   :", tcp_count)
    print("UDP Packets   :", udp_count)
    print("ICMP Packets  :", icmp_count)
    print("Other Packets :", other_count)

    print("======================================")

    print("\nPacket capturing completed!")
    print("Packet logs saved successfully!")


# ==========================================
# 5. PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":

    start_sniffer()
