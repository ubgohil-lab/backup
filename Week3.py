orders = ['milk','bread','eggs']
orders.append('butter')
orders.insert(1,'fruits')
orders.extend(['Rice','oil'])
orders.append('butter')
orders.sort()
orders[orders.index('milk')] = 'almond milk'
orders.insert(0,'rice')
orders.sort()
print(orders[1:3])

#=================================================================

marks = [35,78,92,45,60,88,49,100]
passed = [m for m in marks if m >= 50]
print(passed)
bonous_makrs = [min(m+5, 100) for m in passed]
print(bonous_makrs)
final_score = tuple(bonous_makrs)
indexed_score = [(i,final_score[i]) for i in range(len(final_score))]
print(indexed_score)
final_score[0] = 90
print(final_score)

#================Practical Assignment -1 ================================#
'''
In Lexicon City, encrypted messages are stored as comma-separated words.You are required to identify a special word based on the following rules:

Accept a comma-separated list of words as input.

Find the word with the minimum length.

If multiple words share the same minimum length, print the rightmost such word.

Input Format
A single line containing comma-separated words.

Output Format
Print the required word.
'''

s = input().split(",")

min_len = min(len(word) for word in s)

for word in reversed(s):
    if len(word) == min_len:
        print(word, end = " ")
        break

#===================Practical Assignment -2 ==============================#
#Task Description
'''
You are required to:

Accept a space-separated sequence of positive real numbers.

Convert each number to the greatest integer less than or equal to it.

Print the converted integers separated by commas.
'''

num = input().split()

result = [str(int(float(n))) for n in num]

print(",".join(result))

#========================= Practical Assignment -3 ==================================#
'''
Text analysts compare words based on their lengths. Write a program to perform the following steps:

Accept a comma-separated list of words.

Calculate the average length of the words.

Round up the average to the nearest whole number (Ceiling value).

Count how many words have a length strictly greater than this rounded average.

Input Format:

A single line containing comma-separated words.

Output Format:

Print a single integer count.
'''
import math

words = input().split(",")

lengths = [len(word) for word in words]

avg = sum(lengths) / len(lengths)
ceil_avg = math.ceil(avg)

count = 0
for l in lengths:
    if l > ceil_avg:
        count += 1

print(count)
