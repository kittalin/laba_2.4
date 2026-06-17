import socket
import os

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 8888))
    server.listen(5)
    print("Сервер запущен на порту 8888")
    
    while True:
        client, addr = server.accept()
        print(f"Подключен клиент: {addr}")
        
        while True:
            try:
                cmd = client.recv(1024).decode()
                if not cmd:
                    break
                
                print(f"Получена команда: {cmd}")
                
                if cmd == 'UPLOAD':
                    name = client.recv(1024).decode()
                    
                    size_data = client.recv(1024).decode()
                    if not size_data:
                        break
                    size = int(size_data)
                    
                    data = b''
                    while len(data) < size:
                        chunk = client.recv(4096)
                        if not chunk:
                            break
                        data += chunk
                    
                    if not os.path.exists('server_files'):
                        os.makedirs('server_files')
                    
                    filename = os.path.basename(name)
                    
                    with open(os.path.join('server_files', filename), "wb") as f:
                        f.write(data)
                    
                    client.send(f"Файл {filename} загружен".encode())
                    print(f"Файл {filename} загружен")
                    
                elif cmd == 'DOWNLOAD':
                    name = client.recv(1024).decode()
                    
                    filename = os.path.basename(name)
                    file_path = None
                    
                    if os.path.exists(os.path.join('server_files', filename)):
                        file_path = os.path.join('server_files', filename)
                    elif os.path.exists(filename):
                        file_path = filename
                    
                    if file_path:
                        size = os.path.getsize(file_path)
                        client.send(str(size).encode())
                        
                        client.recv(1024)
                        
                        with open(file_path, "rb") as f:
                            data = f.read()
                            client.send(data)
                        print(f"Файл {filename} отправлен")
                    else:
                        client.send("NOT_FOUND".encode())
                        print(f"Файл {filename} не найден")
                
                else:
                    client.send("UNKNOWN_COMMAND".encode())
                    
            except Exception as e:
                print(f"Ошибка: {e}")
                break
        
        client.close()
        print(f"Клиент {addr} отключен")

if __name__ == "__main__":
    start_server()