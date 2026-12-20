import socket
import threading

HOST = '127.0.0.1'
PORT = 5353  # DNS-like port (avoid needing root for port 53)

# Simple in-memory DNS cache (domain -> IP)
DNS_CACHE = {
    "google.com": "142.250.190.46",
    "facebook.com": "31.13.86.36",
    "youtube.com": "142.250.190.142",
    "wikipedia.org": "198.35.26.96",
    "github.com": "140.82.114.4",
    "localhost": "127.0.0.1",
}


def resolve_domain(domain):
    """Resolve domain to IP using cache first, then system DNS fallback."""
    domain = domain.strip().lower()
    if domain in DNS_CACHE:
        return DNS_CACHE[domain], "CACHE"
    try:
        ip = socket.gethostbyname(domain)
        DNS_CACHE[domain] = ip
        return ip, "SYSTEM DNS"
    except socket.gaierror:
        return None, "ERROR"


def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            query = data.decode('utf-8').strip()
            if not query or query.lower() == 'exit':
                conn.sendall(b"Goodbye!")
                break
            ip, source = resolve_domain(query)
            if ip:
                response = f"{query} -> {ip} (via {source})"
            else:
                response = f"Could not resolve {query}"
            print(f"[{addr}] {query} => {response}")
            conn.sendall(response.encode('utf-8'))
    print(f"[DISCONNECTED] {addr} disconnected.")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"[DNS SERVER] Listening on {HOST}:{PORT}")
        try:
            while True:
                conn, addr = s.accept()
                thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
                thread.start()
                print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")
        except KeyboardInterrupt:
            print("\n[SHUTTING DOWN] DNS server stopped.")


if __name__ == "__main__":
    main()
