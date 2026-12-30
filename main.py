def count_logs(lines):
    logs = {
        "INFO": 0,
        "WARN": 0,
        "ERROR": 0,
        "INVALID": 0
    }
    for line in lines:
        line = line.strip()
        if line in logs:
            logs[line] += 1
        else:
            logs["INVALID"] += 1
    
    return logs

def print_report(log_counts):
    for log_level, count in log_counts.items():         
        print(f"{log_level}: {count}")
    print(f"TOTAL: {sum(log_counts.values())}")


def main():
    try:
        with open("logs.txt", "r") as file:
            result = count_logs(file)

    except FileNotFoundError:
        print("Error: logs.txt not found. Please check the file path.")
    
    else:
        print_report(result)

if __name__ == "__main__":
    main()