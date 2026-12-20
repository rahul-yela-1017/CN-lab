import socket

HOST = '127.0.0.1'
PORT = 5353


def main():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))
        print(f"[CONNECTED] to DNS server at {HOST}:{PORT}")
    except ConnectionRefusedError:
        print("[ERROR] Could not connect to DNS server. Is it running?")
        return

    print("Enter domain names to resolve (type 'exit' to quit).")
    while True:
        domain = input("Enter domain: ").strip()
        if not domain:
            continue
        s.sendall(domain.encode('utf-8'))
        data = s.recv(1024)
        if not data:
            print("[SERVER] Connection closed.")
            break
        response = data.decode('utf-8')
        print(f"[RESULT] {response}")
        if domain.lower() == 'exit':
            break
    s.close()


if __name__ == "__main__":
    main()
