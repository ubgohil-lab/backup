#Regular Expressions (Regex) are used to search, match, and manipulate text patterns.

import re

#re.match()

import re

text = "PythonProgramming"
pattern = "Python"

result = re.match(pattern, text)

if result:
    print("Match found")
else:
    print("No match")

#re.search()
import re

text = "Python Programming"
pattern = "Programming"

result = re.search(pattern, text)

if result:
    print("Found at position:", result.start())

#re.findall()
import re

text = "cat bat rat mat"
pattern = "at"

result = re.findall(pattern, text)
print(result)

#re.sub ==> replace match
import re

text = "I like Java"
pattern = "Java"

new_text = re.sub(pattern, "Python", text)
print(new_text)

#validate mobile number {n}==> Exactly n times, \d==> digit 0 to 9

import re

mobile = "9876543210"

if re.fullmatch(r"\d{10}", mobile):
    print("Valid number")
else:
    print("Invalid number")

#Extract Email
import re

text = "Contact us at info@gmail.com"

emails = re.findall(r"\S+@\S+", text)
print(emails)


#group search

import re

text = "My birth year is 1998"
match = re.search(r"(\d{4})", text)

if match:
    print("Year:", match.group(1))
