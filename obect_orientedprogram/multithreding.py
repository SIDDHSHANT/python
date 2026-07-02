import threading
import time

def go_to_school(name):
    print(f"{name} is Going to school...")
    time.sleep(2)

def do_homework():
    print("Doing homework...")
    time.sleep(3)

def collect_garbage():
    print("Collecting garbage...")
    time.sleep(1)


if __name__ == "__main__":
    t1 = threading.Thread(target=go_to_school ,args=("Siddh",))
    t1.start()
    t2 = threading.Thread(target=do_homework)
    t2.start()
    t3 = threading.Thread(target=collect_garbage)
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("All tasks completed.")