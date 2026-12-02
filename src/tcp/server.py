import socket
import threading

def handle_client(conn, addr):
    print(f"client connected: {addr}")

    buffer = ""

    while True:
        data = conn.recv(1024)

        if not data:
            break

        buffer += data.decode("utf-8")

        while "\n" in buffer:
            message, buffer  = buffer.split("\n", 1)
            print(f"Received message: {message}")

            response = "Message received successfully!"
            conn.sendall(response.encode("utf-8"))

    conn.close()


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("127.0.0.1", 5000))

server_socket.listen()

while True:
    conn, addr = server_socket.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(conn, addr)
    )

    thread.start()
    print(f"client connected: {addr}")