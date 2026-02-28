###Topic: Garbage Collections
import sys
a = 10
print(sys.getrefcount(a))   # reference count
b = a
print(sys.getrefcount(a))   # increases
c = a
print(sys.getrefcount(a))   # increases again
del b
print(sys.getrefcount(a))   # decreases
#-------------------------------------------------------
import gc
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
    def __del__(self):
        print(f"Node {self.data} destroyed")
# Create two nodes
n1 = Node(10)
n2 = Node(20)
n1.next = n2    
n2.prev = n1    
print("Doubly linked list created")
del n1
del n2
print("Variables deleted")
print("Running garbage collector...")
gc.collect()
#------------------------------------------------
a = eval(input("Enter the value:"))
b = eval(input("Enter the value"))
print(a and b)
print(a or b)
print(not a if False else not b )
print(not b)
#------------------------------------------------
a = input("Enter the First boolean value:")
b = input("Enter the second boolean value")
a = a == "True"
b = b == "False"
print(a and b)
print(a or b)
print(not a)
print(not b)
#-------------------------------------------------
s = "  Madam "
s = s.strip().lower()
print(s)
print(s[::-1])
print(s == s[::-1])   # True
#--------------------------------------------------
from collections import Counter
s1 = "aab"
s2 = "cda"
print(Counter(s1) == Counter(s2))
print(Counter(s1))
print(Counter(s2))
#---------------------------------------------------
from collections import Counter
s = "programming"
freq = Counter(s)
result = tuple(freq.items())
print(result)
#--------------------------------------------------
s = "programming"
freq = {}
for char in s:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
print(tuple(freq.items()))
#-------------------------------------------------
import sys

# Remove filename
args = sys.argv[1:]

# Empty dictionary
d = {}

# Loop in steps of 2 (key, value)
for i in range(0, len(args),2):
    d[args[i]] = args[i+1]

print("Dictionary:", d)