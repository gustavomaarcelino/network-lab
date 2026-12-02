
import socket


server_socket: socket.socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server_socket.bind(("127.0.0.1", 5000))

while True:
    data: bytes
    addr: tuple[str, int]

    data, addr = server_socket.recvfrom(1024)

    message: str = data.decode("utf-8")

    print(f"Received from {addr}: {message}")

    response: str = "Message received successfully!"

    server_socket.sendto(
        response.encode("utf-8"),
        addr
    )
