status = {
    "INFO": 0,
    "WARN": 0,
    "ERROR": 0,
    "INVALID": 0
}

try:
    with open("logs.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line in status:
                status[line] += 1
            else:
                status["INVALID"] += 1

except FileNotFoundError:
    print("Error: logs.txt not found. Please check the file path.")
   
else:
    for log_level, count in status.items():         
        print(f"{log_level}: {count}")
    print(f"TOTAL: {sum(status.values())}")

