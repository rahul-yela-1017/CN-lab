import socket

HOST = '127.0.0.1'
PORT = 5000

# Create a UDP socket (connectionless)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind socket to address
server_socket.bind((HOST, PORT))

print("UDP Server is running on {}:{}".format(HOST, PORT))
print("Waiting for client messages...")

try:
    while True:
        # Receive message from client (no connection setup)
        data, address = server_socket.recvfrom(1024)
        message = data.decode('utf-8').strip()
        print("Received from {}: {}".format(address, message))

        if message.lower() == 'exit':
            response = "Server shutting down. Goodbye!"
            server_socket.sendto(response.encode('utf-8'), address)
            print("Sent to {}: {}".format(address, response))
            break

        response = "Server received: {}".format(message)
        server_socket.sendto(response.encode('utf-8'), address)
        print("Sent to {}: {}".format(address, response))
except KeyboardInterrupt:
    print("\nServer stopped by user.")
finally:
    server_socket.close()
    print("Server socket closed.")
