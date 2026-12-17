import sys

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print("=== Cyber Archives Recovery ===")
        filename = sys.argv[1]
        filehandler = None
        try:
            filehandler = open(filename, "r")
            print(f"Accessing file {filename}")
            file_content = filehandler.read()
            print(file_content)
        except Exception as e:
            error_message = f"Error opening file {filename}"
            print(f"{error_message}: {e}")
        finally:
            if filehandler is not None:
                filehandler.close()
                print("----------------")
                print(f"File {filename} closed.")
