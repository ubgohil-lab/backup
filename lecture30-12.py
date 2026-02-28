x = 10

def showx():
    global x 
    x = 50
    print(x)

showx()
print(x)

#for module follow file1.py , file2.py and employee.py and main1.py

def largest_odd_substring(S):
    for i in range(len(S) - 1, -1, -1):
        if int(S[i]) % 2 == 1:
            return S[:i + 1]
    return "-1"
