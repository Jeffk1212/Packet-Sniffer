from scapy.all import IP,TCP, sniff

class PacketSniffer():
    def __init__(self,iface):
        self.iface = iface

    def _parse_packet(self,packet):
        if IP in packet:
            src = packet[IP].src
            dst = packet[IP].dst
            proto = packet[IP].proto

            if TCP in packet:
                flags = packet[TCP].flags
                sport = packet[TCP].sport
                dport = packet[TCP].dport
                print(f"{src}:{sport} --> {dst}:{dport} | TCP Flags : {flags}")
            else:
                PROTO_MAP = {
                            1: "ICMP",
                            2: "IGMP",
                            6: "TCP",
                            17: "UDP",
                            41: "IPv6",
                            47: "GRE",
                            50: "ESP (IPSec)",
                            51: "AH (IPSec)",
                            89: "OSPF",
                            132: "SCTP"
                        }

                print(f"{src} --> {dst} | Protocol: {PROTO_MAP.get(proto)}")
                if not PROTO_MAP.get(proto):
                    print(f"{src} --> {dst} | Protocol : Unknown")
        else:
            print(packet.summary())
            

    def capture(self,count=0):
        sniff(prn = self._parse_packet, store = 0 , count = count, iface = self.iface)

sniffer = PacketSniffer("Wi-Fi")
sniffer.capture()
    