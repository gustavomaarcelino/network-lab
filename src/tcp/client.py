
import socket


client_socket: socket.socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

client_socket.connect(("127.0.0.1", 5000))


while True:
    message: str = input("You: ")

    if message.lower().strip() == "exit":
        break

    client_socket.sendall((message + "\n").encode("utf-8"))

    data: bytes = client_socket.recv(1024)
    response: str = data.decode("utf-8")

    print(f"Server response: {response}")


client_socket.close()
