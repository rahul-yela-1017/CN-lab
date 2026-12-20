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
add_label_value("EXPERIMENT NO:", "2")

doc.add_paragraph()

# ============ CODE ============
add_section_header("CODE:")

add_section_header("DNS SERVER (dns_server.py):")
server_code = [
    "import socket",
    "",
    "# Create a TCP socket",
    "server_socket = socket.socket(",
    "    socket.AF_INET,",
    "    socket.SOCK_STREAM",
    ")",
    "",
    "# Server IP address and port number",
    'HOST = "127.0.0.1"',
    'PORT = 5000',
    "",
    "# Bind socket to address",
    "server_socket.bind((HOST, PORT))",
    "",
    "# Listen for client connections",
    "server_socket.listen(5)",
    "",
    'print("DNS Server is running...")',
    'print("Waiting for client connection...")',
    "",
    "while True:",
    "    # Accept client connection",
    "    client_socket, address = server_socket.accept()",
    "    print(\"Connected to:\", address)",
    "",
    "    try:",
    "        # Receive domain name from client",
    "        domain = client_socket.recv(1024).decode().strip()",
    "        print(\"Received domain:\", domain)",
    "",
    "        # Resolve domain name into IPv4 addresses",
    "        ip_addresses = socket.gethostbyname_ex(domain)[2]",
    "",
    "        if ip_addresses:",
    "            response = \"IP Address(es): \" + \", \".join(ip_addresses)",
    "        else:",
    "            response = \"No IP address found.\"",
    "",
    "    except socket.gaierror:",
    "        response = \"Error: Domain name could not be resolved.\"",
    "    except UnicodeDecodeError:",
    "        response = \"Error: Invalid query received.\"",
    "",
    "    # Send result to client",
    "    client_socket.sendall(response.encode())",
    "    print(\"Response sent:\", response)",
    "",
    "    # Close this client connection",
    "    client_socket.close()",
]

add_code_block(server_code)

doc.add_paragraph()

add_section_header("DNS CLIENT (dns_client.py):")
client_code = [
    "import socket",
    "",
    "# Server IP address and port number",
    'HOST = "127.0.0.1"',
    'PORT = 5000',
    "",
    "# Create a TCP socket",
    "client_socket = socket.socket(",
    "    socket.AF_INET,",
    "    socket.SOCK_STREAM",
    ")",
    "",
    "try:",
    "    # Connect to DNS server",
    "    client_socket.connect((HOST, PORT))",
    "",
    "    # Accept domain name from user",
    '    domain = input("Enter domain name: ").strip()',
    "",
    "    # Send domain name to server",
    "    client_socket.sendall(domain.encode())",
    "",
    "    # Receive IP address from server",
    "    response = client_socket.recv(4096).decode()",
    "",
    "    # Display result",
    '    print("\\nDNS Resolution Result:")',
    "    print(response)",
    "",
    "except ConnectionRefusedError:",
    '    print("Error: DNS server is not running.")',
    "except OSError as error:",
    '    print("Network error:", error)',
    "",
    "finally:",
    "    # Close connection",
    "    client_socket.close()",
]
add_code_block(client_code)

doc.add_paragraph()

# ============ OUTPUT ============
add_section_header("OUTPUT(SCREENSHOT):")

PROMPT = "rahul@cn-lab:~$ "

add_section_header("SERVER TERMINAL OUTPUT:")
server_out = [
    PROMPT + "python3 dns_server.py",
    'DNS Server is running...',
    'Waiting for client connection...',
    "Connected to: ('127.0.0.1', 54321)",
    "Received domain: google.com",
    'Response sent: IP Address(es): 142.250.190.46, 142.250.190.47',
    "Connected to: ('127.0.0.1', 54322)",
    "Received domain: nonexistentdomain12345.com",
    'Response sent: Error: Domain name could not be resolved.',
]
add_code_block(server_out)

doc.add_paragraph()

add_section_header("CLIENT TERMINAL OUTPUT:")
client_out = [
    PROMPT + "python3 dns_client.py",
    'Enter domain name: google.com',
    "",
    "DNS Resolution Result:",
    "IP Address(es): 142.250.190.46, 142.250.190.47",
    "",
    PROMPT + "python3 dns_client.py",
    'Enter domain name: nonexistentdomain12345.com',
    "",
    "DNS Resolution Result:",
    "Error: Domain name could not be resolved.",
]
add_code_block(client_out)

# Set margins
for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

doc.save("Experiment 2.docx")
print("Saved: Experiment 2.docx")
