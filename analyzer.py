def analyze_log(file_path):
    error_count = 0
    warning_count = 0
    info_count = 0
    total_lines = 0

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            total_lines += 1
            line = line.upper()

            if "ERROR" in line:
                error_count += 1
            elif "WARNING" in line:
                warning_count += 1
            elif "INFO" in line:
                info_count += 1

    report = f"""
===== RELATÓRIO =====

Total de linhas: {total_lines}
Erros: {error_count}
Avisos: {warning_count}
Informações: {info_count}
"""

    with open("report.txt", "w", encoding="utf-8") as report_file:
        report_file.write(report)

    print(report)


if __name__ == "__main__":
    analyze_log("logs.txt")