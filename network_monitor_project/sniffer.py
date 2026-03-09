from scapy.all import sniff, IP
import requests

def process_packet(packet):

    if IP in packet:

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        length = len(packet)

        print(f"Packet: {src_ip} -> {dst_ip}")

        data = {
            "src_ip": src_ip,
            "dst_ip": dst_ip,
            "dst_port": 80,
            "packet_length": length
        }

        try:
            r = requests.post("http://127.0.0.1:8000/packet", json=data)
            print("Backend:", r.text)
        except:
            print("Backend not reachable")

sniff(prn=process_packet, store=0)
