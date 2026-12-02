
import socket


client_socket: socket.socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server_address: tuple[str, int] = ("127.0.0.1", 5000)
message: str = "Hello, UDP Server!"

client_socket.sendto(
    message.encode("utf-8"),
    server_address
)

data: bytes
server_addr: tuple[str, int]

data, server_addr = client_socket.recvfrom(1024)

response: str = data.decode("utf-8")

print(f"Server response: {response}")

client_socket.close()
