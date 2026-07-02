import threading
import time

def walking_the_dog():
    time.sleep(8)
    print("You finished wilking your dog")

    
def trash_out():
    time.sleep(2)
    print("You throw out the trash")

    
def get_mail():
    time.sleep(4)
    print("You get the email")

    
chore1 = threading.Thread(target=walking_the_dog)
chore1.start()

chore2 = threading.Thread(target=trash_out)
chore2.start()

chore3 = threading.Thread(target=get_mail)
chore3.start()

chore1.join()
chore2.join()
chore3.join()

print("All work has been done!")
