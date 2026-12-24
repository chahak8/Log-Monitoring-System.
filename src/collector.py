from parser import parse_log

parsed_logs = []

with open("logs/app.log", "r") as file:
    lines = file.readlines()

    for line in lines:
        cleaned_line = line.strip()

        if cleaned_line:
            parsed_log = parse_log(cleaned_line)
            parsed_logs.append(parsed_log)

print(parsed_logs)