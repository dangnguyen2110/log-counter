NUMBER_OF_LOGS = 5

count_info = 0
count_warn = 0
count_error = 0

while count_info + count_warn + count_error < NUMBER_OF_LOGS: 
    log_level = input("Enter log level: ")
    
    if log_level == "INFO":
        count_info += 1
    elif log_level == "WARN":
        count_warn += 1
    elif log_level == "ERROR":
        count_error += 1
    else: 
        print("Invalid. Please try again") 
        
print(f"INFO: {count_info}")
print(f"WARN: {count_warn}")
print(f"ERROR: {count_error}")