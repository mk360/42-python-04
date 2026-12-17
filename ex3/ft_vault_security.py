def secure_archive(filepath: str, action: int,
                   to_write: str = "") -> tuple[bool, str]:
    try:
        if action == 0:
            with open(filepath, "r") as f:
                return (True, f.read())
        else:
            with open(filepath, "w") as f:
                f.write(to_write)
                return (True, to_write)
    except Exception as e:
        return (False, str(e))


if __name__ == "__main__":
    print("Using secure_archive() to read from a non existent file:")
    print(secure_archive("non_existent.txt", 0))
    print("Using secure_archive() to read from an access-protected file:")
    print(secure_archive("/etc/master.passwd", 0))
    print("Using secure_archive() to read from an existing file:")
    print(secure_archive("./test.txt", 0))
    print("Using secure_archive() to write to a file:")
    print(secure_archive("./new_file.txt", 1,
                         "i should be writing this content in the file"))
