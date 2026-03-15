import time
import threading

#1
def create_file(i):
    time.sleep(1)
    with open(f'file_{i}.txt', 'w') as f:
        f.write(f'Файл номер {i}')

#2
start = time.time()

for i in range(100):
    create_file(i)

end = time.time()
print('Время обычного выполнения:', end - start)

#3
threads = []
start = time.time()

for i in range(100):
    t = threading.Thread(target=create_file, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.time()
print('Время многопоточного выполнения:', end - start)
