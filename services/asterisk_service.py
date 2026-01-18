import socket
import threading
import time
import re

class AsteriskService:
    def __init__(self, host='127.0.0.1', port=5038, username='admin', password='password'):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.sock = None
        self.connected = False
        self.lock = threading.Lock()

    def connect(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.settimeout(5)
            self.sock.connect((self.host, self.port))
            self.connected = True
            
            # Login
            response = self.send_action({
                'Action': 'Login',
                'Username': self.username,
                'Secret': self.password
            })
            
            if "Success" in str(response):
                print(f"Connected to Asterisk AMI at {self.host}")
                return True
            else:
                print(f"Asterisk Login Failed: {response}")
                self.connected = False
                return False
        except Exception as e:
            print(f"Asterisk Connection Error: {e}")
            self.connected = False
            return False

    def send_action(self, action_dict):
        """
        Sends an AMI action and waits for the response.
        """
        if not self.connected:
            if not self.connect():
                return None

        with self.lock:
            payload = ""
            for k, v in action_dict.items():
                payload += f"{k}: {v}\r\n"
            payload += "\r\n"
            
            try:
                self.sock.sendall(payload.encode('utf-8'))
                
                # Simple read until \r\n\r\n (Message end)
                # In production, this needs a better buffer reader
                data = b""
                while b"\r\n\r\n" not in data:
                    chunk = self.sock.recv(4096)
                    if not chunk:
                        break
                    data += chunk
                
                return data.decode('utf-8')
            except Exception as e:
                print(f"Error sending action: {e}")
                self.connected = False
                return None

    def reload_configs(self):
        result = self.send_action({'Action': 'Command', 'Command': 'module reload'})
        return result

    def sip_show_peers(self):
        result = self.send_action({'Action': 'Command', 'Command': 'sip show peers'})
        return result

    def get_status(self):
        return self.connected
