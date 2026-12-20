import socket

HOST = '127.0.0.1'
PORT = 5000

# Create a UDP socket (connectionless)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = (HOST, PORT)

print("UDP Client started. Sending messages to {}:{}".format(HOST, PORT))
print("Type 'exit' to quit.\n")

try:
    while True:
        message = input("Enter message: ").strip()
        if not message:
            continue

        # Send message to server (no connection setup)
        client_socket.sendto(message.encode('utf-8'), server_address)

        if message.lower() == 'exit':
            print("Exit sent to server.")
            break

        # Receive response from server
        data, address = client_socket.recvfrom(1024)
        response = data.decode('utf-8')
        print("Server: {}".format(response))
except KeyboardInterrupt:
    print("\nClient stopped by user.")
finally:
    client_socket.close()
    print("Client socket closed.")
