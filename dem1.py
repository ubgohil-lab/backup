# list1 = [12,22,31,14,5,26]

# list1 = list1.sort() #mutates the list but return none
# print(list1)

# list3 = [3,5,1,6]
# list2 = sorted(list3) #does not mutate the list3, must assign value to list2
# print(list2)


# def lyrics_to_frequencies(lyrics):
#     myDict = {}

#     for word in lyrics:
#         if word in myDict:
#             myDict[word] += 1
#         else:
#             myDict[word] = 1

#     return myDict

# words = ["hello", "hi", "hello", "bye", "hi", "hello"]

# result = lyrics_to_frequencies(words)
# print(result)


# def create_grade_dict(names, grades):
#     result = {}

#     for i in range(len(names)):
#         result[names[i]] = grades[i]

#     return result


# names = ["Arav", "Yug", "Rahil"]
# grades = ["A", "B", "C"]

# student_grades = create_grade_dict(names, grades)
# print(student_grades)


# mydict = { 
#      101 : "abc", 
#      102 : "pqr"
# }

# print(mydict.keys())
# print(mydict.values())
# print(mydict)

# for a, b in mydict.items():
#     print(a,b)



# t2 = tuple(map(int, input("Enter the tupple:").split()))
# print(t2)

# element = int(input("Enter the element:"))
# count = 0
# for x in t2: 
#     if x == element:
#         count += 1
# print("element", element, "appears" ,count ,"times")


# def get_grade(student, names, grades, courses):
#     index = names.index(student)
#     return courses[index], grades[index]


# names = ["abc", "pqr", "xyz"]
# grades = ["A", "B+", "A+"]
# courses = ["Python", "C", "Java"]

# course, grade = get_grade("abc", names, grades, courses)

# print("Course:", course)
# print("Grade:", grade)


def get_grade(student, students):
    return students[student]


students = {
    "abc": ("Python", "A"),
    "pqr": ("C", "B+"),
    "xyz": ("Java", "A+")
}

course, grade = get_grade("abc", students)

print("Course:", course)
print("Grade:", grade)
