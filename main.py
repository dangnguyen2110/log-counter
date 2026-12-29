count_info = 0
count_warn = 0
count_error = 0

try:
    with open("logs.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line == "INFO":
                count_info += 1
            elif line == "WARN":
                count_warn += 1
            elif line == "ERROR":
                count_error += 1

except FileNotFoundError:
    print("Error: logs.txt not found. Please check the file path.")
    
else:            
    print(f"INFO: {count_info}")
    print(f"WARN: {count_warn}")
    print(f"ERROR: {count_error}")

