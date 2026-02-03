# Progrm for CRUD FRAMEWORK

import sys
import os

FIELDS_FILE = "field_names.cfg"
MENU_FILE = "menu.cfg"
RECORDS_FILE = "records.dat"

def get_fields():
	if os.path.exists(FIELDS_FILE):
		with open(FIELDS_FILE, "r") as fp_fields_file:
			fields = eval(fp_fields_file.read())
			fields = fields["field_names"]
			fields_count = len(fields)
		return fields, fields_count
	return None, None

def get_primary_key():
    fields = eval(open(FIELDS_FILE).read())
    return fields["primary_key"]

def show_menu():
	if os.path.exists(MENU_FILE):
		with open(MENU_FILE, "r") as menu:
			menu = menu.read()
			if not menu:
				return
			print(menu)
	return

def load_records():
	if os.path.exists(RECORDS_FILE):
		with open(RECORDS_FILE, "r") as fp_records_file:
			records = fp_records_file.read()
			if not records:
				print_no_records_found()
				return []
			return eval(records)
	return []

def save_records(records):
	with open(RECORDS_FILE, "w") as fp_records_file:
		fp_records_file.write(str(records))

def find_record(key_field):
	records = load_records()
	if not records:
		print_no_records_found()
	for record in records:
		if record[0] == key_field:
			return record, records
	primary_key = get_primary_key()
	print(f"{primary_key} not found. ")
	return None, None

def print_success(action):
    print(f"{get_primary_key()} {action} successfully.")

def print_no_records_found():
	primary_key = get_primary_key()
	print(f"No {primary_key}s found. ")
	return

def read_choice():
	choice = int(input("Enter your choice: "))
	return choice

def create_record():
	fields, fields_count = get_fields()
	counter = 0
	record = []
	for counter in range(fields_count):
		record.append(input(f"Enter {fields[counter]}: "))
	record.append('Active')
	records = load_records()
	records.append(record)
	save_records(records)
	primary_key = get_primary_key()
	print_success("created")

def show_all_records():
	records = load_records()
	if not records:
		print_no_records_found()
		return
	fields, fields_count = get_fields()
	counter = 0
	print("--------ALL RECORDS---------")
	for record in records:
		if record[fields_count] == "Active":
			for counter in range(fields_count):
				print(f"{fields[counter]}: {record[counter]}")
			print("-" * 20)
	return

def update_record():
	fields, fields_count = get_fields()
	key_field = input(f"Enter {fields[0]} to update: ")
	record, records = find_record(key_field)
	if not record:
		return
	if record[fields_count] != "Active":
		print("Record is Inactive.")
		return
	for counter in range(1, fields_count):
		print(f"{counter}. Update{fields[counter]}")
	choice = read_choice()
	if 1 <= choice < fields_count:
		record[choice] = input(f"Enter new {fields[choice]}: ")
	save_records(records)
	print(f"{fields[choice]} updated successfully. ")

def delete_record():
	fields, fields_count = get_fields()
	key_field = input(f"Enter {fields[0]} to delete: ")
	record, records = find_record(key_field)
	if not record:
		return
	record[fields_count] = "Inactive"
	save_records(records)
	primary_key = get_primary_key()
	print_success("deleted")

def quit_program():
	sys.exit()

def main():
	while True:
		show_menu()
		choice = read_choice()
		options = [create_record, show_all_records, update_record, delete_record, quit_program]
		if 1<= choice <= len(options):
			options[choice - 1]()
		else:
			print("Invalid choice. ")

if __name__ == "__main__":
	main()

