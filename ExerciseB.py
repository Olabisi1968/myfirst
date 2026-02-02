try:
    f = open("Demo.txt", "r")
    data = f.read()
    
    print(data)
finally:
    f.close()
    print("file close")