with open("example.txt", "r") as f:
    # f_content = f.read(100)
    # print(f_content)
    # f_content = f.read(100)
    # print(f_content)
    # print("Cursor in line", f.tell())
    # size_to_read = 100
    # file_contents= f.read(size_to_read)
    # # print("Cursor in line", f.tell())
    # # f.tell()
    # print(file_contents)
    # f.seek(0)
    # file_contents = f.read(size_to_read)
    # print(file_contents)
    # while len(file_contents) > 0:
    #     print(file_contents, end="*")
    #     file_contents= f.read(size_to_read)
    # f.write("This is Second test")

    with open ("example2.txt", "w") as a:
        f_content = f.read()
        # print(f_content)
        # f.write(f_content)
        a.write(f_content)


# with open("data.txt", "r") as f:
#     print("Pointer at start:", f.tell())
    
#     line = f.readline()
#     print("First line:", line.strip())
    
#     f.seek(0)
    
#     line_again = f.readline()
#     print("First line again:", line_again.strip())
