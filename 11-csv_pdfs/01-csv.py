# CSV - Comma Separated Variables

import csv

folder_path_rel = "11-csv_pdfs/"

# Open the file
data = open(folder_path_rel+'example.csv', encoding='utf-8')

# CSV Reader
csv_data = csv.reader(data, delimiter=',')

# Reformat into Python object
data_lines = list(csv_data)
header = data_lines[0]
print(header)

# Grab full emails and names
all_emails = []
full_names = []
for line in data_lines[1:]:
    all_emails.append(line[3])
    full_names.append(line[1] + " " + line[2])
print(all_emails[:5])
print(full_names[:5])

# Save data
data_save = open(folder_path_rel+'save.csv', mode='w', newline='', encoding='utf-8')
csv_writer = csv.writer(data_save, delimiter=',')
csv_writer.writerow([full_names, all_emails])

data.close()
data_save.close()