import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext

class ChatClient:
    def __init__(self, root):
        self.root = root
        self.root.title("LAN Chat")
        self.root.geometry("400x500")
        
        # Ask for server IP and username before showing the chat window
        self.server_ip = simpledialog.askstring("Server IP", "Enter server IP address:", parent=root)
        self.username = simpledialog.askstring("Username", "Enter your username:", parent=root)
        
        # Connect to the server
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect((self.server_ip, 5555))
        self.client_socket.send(self.username.encode('utf-8'))
        
        # Build the chat window UI
        self.chat_area = scrolledtext.ScrolledText(root, state='disabled', wrap='word')
        self.chat_area.pack(padx=10, pady=10, fill='both', expand=True)
        
        bottom_frame = tk.Frame(root)
        bottom_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        self.message_entry = tk.Entry(bottom_frame)
        self.message_entry.pack(side='left', fill='x', expand=True, padx=(0, 5))
        self.message_entry.bind('<Return>', self.send_message)  # Enter key sends too
        
        send_button = tk.Button(bottom_frame, text="Send", command=self.send_message)
        send_button.pack(side='right')
        
        # Start listening for incoming messages in the background
        receive_thread = threading.Thread(target=self.receive_messages)
        receive_thread.daemon = True
        receive_thread.start()
    
    def display_message(self, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert('end', message + '\n')
        self.chat_area.config(state='disabled')
        self.chat_area.see('end')  # auto-scroll to latest message
    
    def send_message(self, event=None):
        message = self.message_entry.get()
        if message:
            full_message = f"{self.username}: {message}"
            self.client_socket.send(full_message.encode('utf-8'))
            self.display_message(f"You: {message}")
            self.message_entry.delete(0, 'end')
    
    def receive_messages(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if message:
                    self.display_message(message)
                else:
                    break
            except:
                break

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatClient(root)
    root.mainloop()