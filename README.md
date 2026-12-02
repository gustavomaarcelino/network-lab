
# Network Lab

A hands-on networking project using Python to explore network communication and protocols.

## Technologies

- Python
- TCP
- UDP
- Socket Programming
- Multithreading

## Features

- TCP client-server communication.
- UDP client-server communication.
- Multiple TCP client connections using threads.
- Message encoding and decoding using UTF-8.
- TCP message framing using a newline delimiter.

## Project Structure

```text
network-lab/
├── src/
│   ├── tcp/
│   │   ├── client.py
│   │   └── server.py
│   └── udp/
│       ├── client.py
│       └── server.py
├── .gitignore
└── README.md
```

## How to Run

### TCP

Start the server:

```bash
python src/tcp/server.py
```

In another terminal, start the client:

```bash
python src/tcp/client.py
```

### UDP

Start the server:

```bash
python src/udp/server.py
```

In another terminal, start the client:

```bash
python src/udp/client.py
```

## Project Status

This project is under development.
