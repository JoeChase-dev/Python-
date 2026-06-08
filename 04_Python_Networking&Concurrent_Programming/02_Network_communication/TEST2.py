from socket import *
from threading import Thread


def recv_data():
    while True:
        recv_data = client_socket.recv(1024)  # 接收数据,最大1024字节
        recv_content = recv_data.decode('gbk')
        print(f"收到信息:{recv_content}")
        if recv_data == "end":
            print(f'服务器已关闭连接')
            break


def send_data():
    while True:
        msg = input('>')
        client_socket.send(msg.encode('gbk'))
        if msg == "end":
            break


if __name__ == '__main__':

    client_socket = socket(AF_INET, SOCK_STREAM)# 创建TCP套接字
    client_socket.connect(('127.0.0.1',8001)) # 连接服务器
    t1 = Thread(target = recv_data)
    t2 = Thread(target = send_data)
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    client_socket.close()