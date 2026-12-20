import socket

HOST = '127.0.0.1'
PORT = 5000

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            print(f"[CONNECTED] to server at {HOST}:{PORT}")
        except ConnectionRefusedError:
            print("[ERROR] Could not connect to server. Is it running?")
            return

        while True:
            message = input("Enter message (type 'exit' to quit): ")
            s.sendall(message.encode('utf-8'))
            data = s.recv(1024)
            if not data:
                print("[SERVER] Connection closed.")
                break
            print(f"[SERVER] {data.decode('utf-8')}")
            if message.lower() == 'exit':
                break

if __name__ == "__main__":
    main()
