import datetime
target_date = datetime.datetime(2027,1,2 ,12,30,1)
current_time = datetime.datetime.now()

if target_date < current_time:
    print("The date has already passed")

else:
    print("The date has not passed yet!")