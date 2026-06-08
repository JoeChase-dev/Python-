from threading import Thread
from socket import  *

def recv_data():
    while True:
        recv_data = client_socket.recv(1024)  # 接收数据,最大1024字节
        recv_content = recv_data.decode('gbk')
        print(f"收到信息:{recv_content},来自:{client_info}")
        if recv_data == "end":
            break
def send_data():
    while True:
        msg = input('>')
        client_socket.send(msg.encode('gbk'))
        if msg == "end":
            break


if __name__ == '__main__':
    server_socket = socket(AF_INET, SOCK_STREAM)# 创建TCP套接字
    server_socket.bind(('127.0.0.1',8001))
    server_socket.listen(5)
    print("等待客户端连接...")
    client_socket,client_info = server_socket.accept()   # client_info 是客户端的地址信息, client_socket是客户端套接字
    print(f"客户端{client_info}连接成功")

    t1 = Thread(target = recv_data)
    t2 = Thread(target = send_data)
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    client_socket.close()
    server_socket.close()