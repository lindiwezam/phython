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