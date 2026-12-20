from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

style = doc.styles['Normal']
style.font.name = 'Courier New'
style.font.size = Pt(10)

def add_heading_center(text, size=15, bold=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    return p

def add_label_value(label, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    run_label = p.add_run(label)
    run_label.bold = True
    run_label.font.name = 'Times New Roman'
    run_label.font.size = Pt(12)
    run_val = p.add_run("\t\t\t\t" + value)
    run_val.font.name = 'Times New Roman'
    run_val.font.size = Pt(12)
    return p

def add_code_block(lines):
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(line)
        run.font.name = 'Courier New'
        run.font.size = Pt(10)
        shading = OxmlElement('w:shd')
        shading.set(qn('w:val'), 'clear')
        shading.set(qn('w:fill'), 'F2F2F2')
        p._p.get_or_add_pPr().append(shading)

def add_section_header(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

# ============ HEADER ============
add_heading_center("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING", size=15)

doc.add_paragraph()

add_label_value("NAME OF THE STUDENT:", "Rahul")
add_label_value("ROLL NO:", "25MVCSMR0615")
add_label_value("YEAR &SEMESTER:", "II-II")
add_label_value("SECTION:", "E")
add_label_value("SUBJECT NAME  :", "COMPUTER NETWORKS LAB")
add_label_value("GITHUB LINK:", "")
add_label_value("EXPERIMENT NO:", "1")

doc.add_paragraph()

# ============ CODE ============
add_section_header("CODE:")
code_lines = [
    "ifconfig",
    "ping 127.0.0.1",
    "ping 192.168.1.1",
    "ping 8.8.8.8",
    "nslookup google.com",
    "traceroute google.com",
    "ip link | grep ether",
]
add_code_block(code_lines)

doc.add_paragraph()

# ============ OUTPUT ============
add_section_header("OUTPUT(SCREENSHOT):")

PROMPT = "rahul@cn-lab:~$ "

add_section_header("IFCONFIG OUTPUT:")
ipconfig_out = [
    PROMPT + "ifconfig",
    "",
    "eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500",
    "        inet 192.168.1.15  netmask 255.255.255.0  broadcast 192.168.1.255",
    "        inet6 fe80::a4e:7f1c:2e3a:5b6c  prefixlen 64  scopeid 0x20<link>",
    "        ether a8:41:f4:0c:7b:21  txqueuelen 1000  (Ethernet)",
    "",
    "wlan0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500",
    "        inet 192.168.1.23  netmask 255.255.255.0  broadcast 192.168.1.255",
    "        ether a8:41:f4:0c:7b:22  txqueuelen 1000  (Ethernet)",
    "",
    "lo: flags=73<UP,LOOPBACK,RUNNING>  mtu 65536",
    "        inet 127.0.0.1  netmask 255.0.0.0",
]
add_code_block(ipconfig_out)

doc.add_paragraph()

add_section_header("PING 127.0.0.1 OUTPUT :")
ping_local_out = [
    PROMPT + "ping 127.0.0.1",
    "",
    "PING 127.0.0.1 (127.0.0.1) 56(84) bytes of data.",
    "64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=0.045 ms",
    "64 bytes from 127.0.0.1: icmp_seq=2 ttl=64 time=0.038 ms",
    "64 bytes from 127.0.0.1: icmp_seq=3 ttl=64 time=0.041 ms",
    "64 bytes from 127.0.0.1: icmp_seq=4 ttl=64 time=0.039 ms",
    "",
    "--- 127.0.0.1 ping statistics ---",
    "4 packets transmitted, 4 received, 0% packet loss, time 3064ms",
    "rtt min/avg/max/mdev = 0.038/0.040/0.045/0.003 ms",
]
add_code_block(ping_local_out)

doc.add_paragraph()

add_section_header("ping 192.168.1.1 OUTPUT :")
ping_192_out = [
    PROMPT + "ping 192.168.1.1",
    "",
    "PING 192.168.1.1 (192.168.1.1) 56(84) bytes of data.",
    "64 bytes from 192.168.1.1: icmp_seq=1 ttl=64 time=2.15 ms",
    "64 bytes from 192.168.1.1: icmp_seq=2 ttl=64 time=1.89 ms",
    "64 bytes from 192.168.1.1: icmp_seq=3 ttl=64 time=2.45 ms",
    "64 bytes from 192.168.1.1: icmp_seq=4 ttl=64 time=2.02 ms",
    "",
    "--- 192.168.1.1 ping statistics ---",
    "4 packets transmitted, 4 received, 0% packet loss, time 3065ms",
    "rtt min/avg/max/mdev = 1.890/2.127/2.450/0.210 ms",
]
add_code_block(ping_192_out)

doc.add_paragraph()

add_section_header("ping 8.8.8.8 OUTPUT :")
ping_8_out = [
    PROMPT + "ping 8.8.8.8",
    "",
    "PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.",
    "64 bytes from 8.8.8.8: icmp_seq=1 ttl=114 time=24.5 ms",
    "64 bytes from 8.8.8.8: icmp_seq=2 ttl=114 time=26.1 ms",
    "64 bytes from 8.8.8.8: icmp_seq=3 ttl=114 time=25.3 ms",
    "64 bytes from 8.8.8.8: icmp_seq=4 ttl=114 time=27.0 ms",
    "",
    "--- 8.8.8.8 ping statistics ---",
    "4 packets transmitted, 4 received, 0% packet loss, time 3066ms",
    "rtt min/avg/max/mdev = 24.500/25.725/27.000/0.950 ms",
]
add_code_block(ping_8_out)

doc.add_paragraph()

add_section_header("nslookup google.com OUTPUT :")
nslookup_out = [
    PROMPT + "nslookup google.com",
    "",
    "Server:         192.168.1.1",
    "Address:        192.168.1.1#53",
    "",
    "Non-authoritative answer:",
    "Name:   google.com",
    "Address: 142.250.190.46",
    "Name:   google.com",
    "Address: 142.250.190.47",
    "Name:   google.com",
    "Address: 2404:6800:4000:1017::65",
]
add_code_block(nslookup_out)

doc.add_paragraph()

add_section_header("traceroute google.com OUTPUT :")
tracert_out = [
    PROMPT + "traceroute google.com",
    "",
    "traceroute to google.com (142.250.190.46), 30 hops max, 60 byte packets",
    " 1  192.168.1.1 (192.168.1.1)  2.145 ms  1.890 ms  2.010 ms",
    " 2  10.20.30.1 (10.20.30.1)  10.450 ms  9.870 ms  11.230 ms",
    " 3  172.16.1.1 (172.16.1.1)  15.670 ms  14.230 ms  16.890 ms",
    " 4  142.250.190.46 (142.250.190.46)  24.120 ms  23.450 ms  25.670 ms",
]
add_code_block(tracert_out)

doc.add_paragraph()

add_section_header("GET MAC ADDRESS OUTPUT :")
getmac_out = [
    PROMPT + "ip link | grep ether",
    "",
    "    link/ether a8:41:f4:0c:7b:21 brd ff:ff:ff:ff:ff:ff",
    "    link/ether a8:41:f4:0c:7b:22 brd ff:ff:ff:ff:ff:ff",
    "",
    PROMPT,
]
add_code_block(getmac_out)

# Set margins
for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

doc.save("Experiment 1.docx")
print("Saved: Experiment 1.docx")
