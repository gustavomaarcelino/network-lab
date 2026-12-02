
import socket
import threading


def handle_client(conn: socket.socket, addr: tuple[str, int]) -> None:
    print(f"client connected: {addr}")

    buffer: str = ""

    while True:
        data: bytes = conn.recv(1024)

        if not data:
            break

        buffer += data.decode("utf-8")

        while "\n" in buffer:
            message: str
            message, buffer = buffer.split("\n", 1)

            print(f"Received message: {message}")

            response: str = "Message received successfully!"
            conn.sendall(response.encode("utf-8"))

    conn.close()


server_socket: socket.socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server_socket.bind(("127.0.0.1", 5000))
server_socket.listen()

while True:
    conn: socket.socket
    addr: tuple[str, int]

    conn, addr = server_socket.accept()

    thread: threading.Thread = threading.Thread(
        target=handle_client,
        args=(conn, addr)
    )

    thread.start()
    print(f"client connected: {addr}")
