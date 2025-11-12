"""
DataConverterPro - Day 3 (Group by format with logging)
-------------------------------------------------------
Goal:
- Group files by original format
- Ask user once per group for desired output format
- Convert all files in that group
- Log all conversions and errors
"""

import os
import pandas as pd
from sqlalchemy import create_engine
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
import json

# --- Step 1: Detect folders ---
project_folder = os.getcwd()
input_folder = os.path.join(project_folder, "Input")
output_folder = os.path.join(project_folder, "Output")

os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)

# --- Step 2: Create log file ---
log_file = os.path.join(output_folder, "log.txt")
with open(log_file, "w", encoding="utf-8") as log:
    log.write("DataConverterPro Log\n")
    log.write("===================\n")

# --- Step 3: List input files ---
input_files = os.listdir(input_folder)
if not input_files:
    print("No files in Input folder. Add files first.")
    exit()

# --- Step 4: Group files by original format ---
file_groups = {}
for f in input_files:
    ext = os.path.splitext(f)[1].lower()
    if ext not in file_groups:
        file_groups[ext] = []
    file_groups[ext].append(f)

# --- Step 5: Function to ask output format ---
def ask_format(files_list):
    print("\nFiles in this group:", files_list)
    print("Choose output format: csv / pdf / sql / json")
    while True:
        fmt = input("Enter format: ").lower()
        if fmt in ["csv","pdf","sql","json"]:
            return fmt
        print("Invalid choice, try again.")

# --- Step 6: Process each group ---
for ext, files_list in file_groups.items():
    print(f"\nProcessing files with original format '{ext}'")
    output_format = ask_format(files_list)

    for file_name in files_list:
        file_path = os.path.join(input_folder, file_name)
        base_name = os.path.splitext(file_name)[0]
        output_file_path = os.path.join(output_folder, f"{base_name}.{output_format}")

        try:
            # --- Read file ---
            if ext == ".csv":
                data = pd.read_csv(file_path)
            elif ext in [".xlsx", ".xls"]:
                data = pd.read_excel(file_path)
            elif ext == ".txt":
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = f.readlines()
            else:
                message = f"Skipped unsupported file: {file_name}"
                print(message)
                with open(log_file, "a", encoding="utf-8") as log:
                    log.write(message + "\n")
                continue

            if len(data) == 0:
                message = f"Warning: {file_name} is empty!"
                print(message)
                with open(log_file, "a", encoding="utf-8") as log:
                    log.write(message + "\n")
                continue

            # --- Convert and save ---
            if output_format == "csv":
                if isinstance(data, pd.DataFrame):
                    data.to_csv(output_file_path, index=False)
                else:
                    with open(output_file_path, 'w', encoding='utf-8') as f:
                        f.writelines(data)

            elif output_format == "json":
                if isinstance(data, pd.DataFrame):
                    data.to_json(output_file_path, orient="records", indent=4)
                else:
                    json_data = [{"line": line.strip()} for line in data]
                    with open(output_file_path, 'w', encoding='utf-8') as f:
                        f.write(json.dumps(json_data, indent=4))

            elif output_format == "sql":
                if isinstance(data, pd.DataFrame):
                    engine = create_engine(f"sqlite:///{output_file_path}")
                    data.to_sql(base_name, con=engine, index=False, if_exists='replace')
                else:
                    message = f"SQL export not supported for TXT file: {file_name}"
                    print(message)
                    with open(log_file, "a", encoding="utf-8") as log:
                        log.write(message + "\n")
                    continue

            elif output_format == "pdf":
                if isinstance(data, pd.DataFrame):
                    doc = SimpleDocTemplate(output_file_path, pagesize=letter)
                    table_data = [data.columns.tolist()] + data.values.tolist()
                    table = Table(table_data)
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0,0), (-1,0), colors.gray),
                        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
                        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                        ('GRID', (0,0), (-1,-1), 1, colors.black)
                    ]))
                    doc.build([table])
                else:
                    message = f"PDF export not supported for TXT file: {file_name}"
                    print(message)
                    with open(log_file, "a", encoding="utf-8") as log:
                        log.write(message + "\n")
                    continue

            message = f"Converted {file_name} -> {output_file_path}"
            print(message)
            with open(log_file, "a", encoding="utf-8") as log:
                log.write(message + "\n")

        except Exception as e:
            message = f"Error converting {file_name}: {e}"
            print(message)
            with open(log_file, "a", encoding="utf-8") as log:
                log.write(message + "\n")

print("\nAll files processed. Check the Output folder and log.txt for details.")
