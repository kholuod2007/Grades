# برنامج حساب متوسط الدرجات

name = input("ادخلي اسمك: ")

subjects = []
grades = []

num = int(input("كم عدد المواد؟ "))

for i in range(num):
    subject = input("اسم المادة: ")
    grade = float(input("درجة المادة: "))

    subjects.append(subject)
    grades.append(grade)

average = sum(grades) / num

print("\n--- النتيجة ---")
print("اسم الطالب:", name)

for i in range(num):
    print(subjects[i], ":", grades[i])

print("المتوسط =", average)
