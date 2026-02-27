import time

current_time_s = time.time() + 1
while current_time_s >= 0:
    current_time_s -= 1
    utc_time = time.gmtime(current_time_s)
    formatted_time = time.strftime("%H:%M:%S", utc_time)
    print(f"{formatted_time}")
    time.sleep(1)
