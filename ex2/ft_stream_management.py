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
            lines = file_content.split("\n")
            i = 0
            while i < len(lines):
                lines[i] += "#"
                print(lines[i])
                i += 1
            print("Please enter the file to save them to: ")
            new_filename = sys.stdin.readline().rstrip("\n")
            if new_filename != "":
                new_filefd = open(new_filename, "w")
                new_filefd.write("\n".join(lines))
                new_filefd.close()
                print("File saved, thank you and goodbye.")
            else:
                print("New file not saved.")
        except Exception as e:
            error_message = f"Error opening file {filename}"
            print(f"{error_message}: {e}", file=sys.stderr)
            print("File not saved")
        finally:
            if filehandler is not None:
                filehandler.close()
    else:
        print("No file specified, aborting")
