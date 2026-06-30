import socket
import threading
from datetime import datetime

clients = {}  # Changed: now stores socket -> username

def handle_client(client_socket, address):
    try:
        # First message from client is always their username
        username = client_socket.recv(1024).decode('utf-8')
        clients[client_socket] = username
        
        # Announce that someone joined
        join_message = f"--- {username} has joined the chat ---"
        print(join_message)
        broadcast(join_message, client_socket)
        
        while True:
            message = client_socket.recv(1024).decode('utf-8')
            
            if not message:
                break
            
            timestamp = datetime.now().strftime('%H:%M')
            timestamped_message = f"[{timestamp}] {message}"
            
            print(f"Message received: {timestamped_message}")
            broadcast(timestamped_message, client_socket)
    
    except:
        pass
    
    finally:
        # This runs when the client disconnects
        if client_socket in clients:
            username = clients[client_socket]
            leave_message = f"--- {username} has left the chat ---"
            print(leave_message)
            del clients[client_socket]
            broadcast(leave_message, client_socket)
        client_socket.close()

def broadcast(message, sender_socket):
    for client in list(clients.keys()):
        if client != sender_socket:
            try:
                client.send(message.encode('utf-8'))
            except:
                if client in clients:
                    del clients[client]

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', 5555))
    server.listen(5)
    
    print("Server started. Waiting for connections...")
    
    while True:
        client_socket, address = server.accept()
        print(f"New connection from {address}")
        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()

start_server()