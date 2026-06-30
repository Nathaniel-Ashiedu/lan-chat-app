import socket
import threading

def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if message:
                print(f"\n{message}\nYou: ", end='')
            else:
                break
        except:
            print("Connection lost.")
            client_socket.close()
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    server_ip = input("Enter server IP address: ")
    client.connect((server_ip, 5555))
    
    username = input("Enter your username: ")
    client.send(username.encode('utf-8'))  # Send username first, separately
    
    receive_thread = threading.Thread(target=receive_messages, args=(client,))
    receive_thread.daemon = True
    receive_thread.start()
    
    print("Connected! Start typing messages (type 'quit' to exit).")
    
    while True:
        message = input("You: ")
        if message.lower() == 'quit':
            client.close()
            break
        full_message = f"{username}: {message}"
        client.send(full_message.encode('utf-8'))

start_client()