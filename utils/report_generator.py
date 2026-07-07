def generate_report(data):
    with open("outputs/report.txt", "w") as f:
        f.write("=== Exam Report ===\n")
        for key, value in data.items():
            f.write(f"{key}: {value}\n")