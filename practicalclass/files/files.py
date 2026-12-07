# file = open("practicalclass/files/file.txt", "r")
with open("practicalclass/files/file.txt", "r") as file:
    content = file.read()
    print(content)
