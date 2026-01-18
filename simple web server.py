from socket import *
import os

serverPort = 6789

serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)

print(f"The server is ready to receive on port {serverPort}")

while True:
    connectionSocket, addr = serverSocket.accept()

    try:
        message = connectionSocket.recv(1024).decode()

        if not message:
            raise ValueError("Empty message received")

        parts = message.split()
        if len(parts) < 2:
            raise ValueError("Invalid HTTP request")

        path = parts[1]

        if path == "/":
            body = "<html><body><h1>Hello World</h1></body></html>"
            response = "HTTP/1.1 200 OK\r\n"
            response += "Content-Type: text/html\r\n"
            response += f"Content-Length: {len(body)}\r\n"
            response += "\r\n"
            response += body

        else:
            raise IOError("Not Found")

    except IOError:
        body = "<html><body><h1>404 Not Found</h1></body></html>"
        response = "HTTP/1.1 404 Not Found\r\n"
        response += "Content-Type: text/html\r\n"
        response += f"Content-Length: {len(body)}\r\n"
        response += "\r\n"
        response += body

    except ValueError:
        body = "<html><body><h1>400 Bad Request</h1></body></html>"
        response = "HTTP/1.1 400 Bad Request\r\n"
        response += "Content-Type: text/html\r\n"
        response += f"Content-Length: {len(body)}\r\n"
        response += "\r\n"
        response += body

    connectionSocket.sendall(response.encode())
    connectionSocket.close()
