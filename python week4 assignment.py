def open_file(filename):
    try:
     with open(filename, 'r') as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist")
    except PermissionError:
        print(f"Error: you do not have permission to read '{filename}'.")

def main():
    filename = input("Engter the filename: ")
    content = open(filename)
    if content:
        print(content)
        
        if __name__ ==  "__main__":
            main()

def modify_file(input_filename, output_filename):
    try:
        with open(input_filename, 'r') as input_file:
             content = input_file.read()
        modified_content = content.upper()
        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)
        print(f"Modiefied content has been written to{output_filename}")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist")
    except PermissionError:
        print(f"Error: you do not have permission to read '{input_filename}' or to write to '{output_filename}.")

def main():
    input_filename = input("Enter the filename: ")
    output_filename = f"modified_{input_filename}"
    modify_file(input_filename, output_filename)
        
if __name__ ==  "__main__":
            main()