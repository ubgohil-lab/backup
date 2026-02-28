
with open("demo.txt", "r") as s:
    content = s.readline()
    allcon = s.readlines()
    print(content)
    print(allcon)
    
with open("demo.txt", "a") as p: 
    p.write("This will be my next line ")
    p.write("\n hello again ")
    #print(p)


with open("demo.txt", "r") as d:
    print(d.tell())
    d.seek(6)
    print(d.read()) #read form 6 bytes 


with open("demo.txt", "r") as d:
    d.seek(0,1)
    print(d.read()) #read form 6 bytes     

f = open("demo.txt", "rb")
f.seek(-3, 0) 
print(f.read())     
print(f.tell())  # file size
f.close()

with open("demo.txt", "r") as f:
    text = f.read()

lines = text.count("\n") + 1
words = len(text.split())
chars = len(text)

print(lines, words, chars)

with open("demo.txt", "r") as f:
    f.seek(3)
    print(f.read(2))
    print(f.tell())
    f.seek(1)
    print(f.read())
