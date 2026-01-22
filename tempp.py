try:
    file=open("movies1.txt","r")
    print(file.read())
except FileNotFoundError:
    print("file not found")
finally:
    print("program ends")