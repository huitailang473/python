import threading

list1 =[]

def write(num):
    suo.acquire()
    for i in range(num):
        list1.append(i)
        print(f'添加的数据{i}')
    suo.release()

def read():
    suo.acquire()
    for i in list1:
        print(f'读取的数据是{i}')
    suo.release()

if __name__ == '__main__':
    suo = threading.Lock()
    task1 = threading.Thread(target=write,args=(5,))
    task2 = threading.Thread(target=read)
    task1.start()
    task2.start()