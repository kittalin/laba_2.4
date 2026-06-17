import socket
import os

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 8888))
    print("Подключен к серверу")
    print("Команды: upload <файл> , download <файл> , exit")
    
    while True:
        cmd = input("> ")
        
        if cmd == 'exit':
            break
        
        parts = cmd.split()
        if len(parts) < 2:
            print("Нужно: upload <файл> или download <файл>")
            continue
        
        action = parts[0]
        name = parts[1]
        
        try:
            if action == 'upload':
                if not os.path.exists(name):
                    print(f"Файл {name} не найден")
                    continue
                
                client.send(b'UPLOAD')
                client.send(name.encode())
                
                with open(name, "rb") as f:
                    data = f.read()
                
                client.send(str(len(data)).encode())
                client.send(data)
                
                resp = client.recv(1024).decode()
                print(resp)
            
            elif action == 'download':
                client.send(b'DOWNLOAD')
                client.send(name.encode())
                
                resp = client.recv(1024).decode()
                
                if resp == 'NOT_FOUND':
                    print("Файл не найден на сервере")
                else:
                    size = int(resp)
                    client.send(b'READY')
                    
                    data = b''
                    while len(data) < size:
                        chunk = client.recv(4096)
                        if not chunk:
                            break
                        data += chunk
                    
                    if not os.path.exists('downloaded'):
                        os.makedirs('downloaded')
                    
                    with open(os.path.join('downloaded', name), "wb") as f:
                        f.write(data)
                    print(f"Скачан: {name} (размер: {len(data)} байт)")
            
            else:
                print("Неизвестная команда. Используйте: upload, download или exit")
                
        except Exception as e:
            print(f"Ошибка: {e}")
            break
    
    client.close()
    print("Отключено")

if __name__ == "__main__":
    start_client()