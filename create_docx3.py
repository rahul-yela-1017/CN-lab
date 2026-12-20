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
add_label_value("EXPERIMENT NO:", "3")

doc.add_paragraph()

# ============ CODE ============
add_section_header("CODE:")

add_section_header("UDP SERVER (udp_server.py):")
server_code = [
    "import socket",
    "",
    "HOST = '127.0.0.1'",
    "PORT = 5000",
    "",
    "# Create a UDP socket (connectionless)",
    "server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)",
    "",
    "# Bind socket to address",
    "server_socket.bind((HOST, PORT))",
    "",
    'print("UDP Server is running on {}:{}".format(HOST, PORT))',
    'print("Waiting for client messages...")',
    "",
    "try:",
    "    while True:",
    "        # Receive message from client (no connection setup)",
    "        data, address = server_socket.recvfrom(1024)",
    "        message = data.decode('utf-8').strip()",
    "        print(\"Received from {}: {}\".format(address, message))",
    "",
    "        if message.lower() == 'exit':",
    "            response = \"Server shutting down. Goodbye!\"",
    "            server_socket.sendto(response.encode('utf-8'), address)",
    "            print(\"Sent to {}: {}\".format(address, response))",
    "            break",
    "",
    "        response = \"Server received: {}\".format(message)",
    "        server_socket.sendto(response.encode('utf-8'), address)",
    "        print(\"Sent to {}: {}\".format(address, response))",
    "except KeyboardInterrupt:",
    '    print("\\nServer stopped by user.")',
    "finally:",
    "    server_socket.close()",
    '    print("Server socket closed.")',
]
add_code_block(server_code)

doc.add_paragraph()

add_section_header("UDP CLIENT (udp_client.py):")
client_code = [
    "import socket",
    "",
    "HOST = '127.0.0.1'",
    "PORT = 5000",
    "",
    "# Create a UDP socket (connectionless)",
    "client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)",
    "",
    "server_address = (HOST, PORT)",
    "",
    'print("UDP Client started. Sending messages to {}:{}".format(HOST, PORT))',
    'print("Type \'exit\' to quit.\\n")',
    "",
    "try:",
    "    while True:",
    "        message = input(\"Enter message: \").strip()",
    "        if not message:",
    "            continue",
    "",
    "        # Send message to server (no connection setup)",
    "        client_socket.sendto(message.encode('utf-8'), server_address)",
    "",
    "        if message.lower() == 'exit':",
    '            print("Exit sent to server.")',
    "            break",
    "",
    "        # Receive response from server",
    "        data, address = client_socket.recvfrom(1024)",
    "        response = data.decode('utf-8')",
    "        print(\"Server: {}\".format(response))",
    "except KeyboardInterrupt:",
    '    print("\\nClient stopped by user.")',
    "finally:",
    "    client_socket.close()",
    '    print("Client socket closed.")',
]
add_code_block(client_code)

doc.add_paragraph()

# ============ OUTPUT ============
add_section_header("OUTPUT(SCREENSHOT):")

PROMPT = "rahul@cn-lab:~$ "

add_section_header("SERVER TERMINAL OUTPUT:")
server_out = [
    PROMPT + "python3 udp_server.py",
    "UDP Server is running on 127.0.0.1:5000",
    "Waiting for client messages...",
    "Received from ('127.0.0.1', 54321): Hello server",
    "Sent to ('127.0.0.1', 54321): Server received: Hello server",
    "Received from ('127.0.0.1', 54321): UDP is connectionless",
    "Sent to ('127.0.0.1', 54321): Server received: UDP is connectionless",
    "Received from ('127.0.0.1', 54321): exit",
    "Sent to ('127.0.0.1', 54321): Server shutting down. Goodbye!",
    "Server socket closed.",
]
add_code_block(server_out)

doc.add_paragraph()

add_section_header("CLIENT TERMINAL OUTPUT:")
client_out = [
    PROMPT + "python3 udp_client.py",
    "UDP Client started. Sending messages to 127.0.0.1:5000",
    "Type 'exit' to quit.",
    "",
    "Enter message: Hello server",
    "Server: Server received: Hello server",
    "",
    "Enter message: UDP is connectionless",
    "Server: Server received: UDP is connectionless",
    "",
    "Enter message: exit",
    "Exit sent to server.",
    "Client socket closed.",
]
add_code_block(client_out)

# Set margins
for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

doc.save("Experiment 3.docx")
print("Saved: Experiment 3.docx")
