count = 0
N = 20
# Normal If else
if count == N:
    count = 0
else:
    count = N + 1
print(count)

count1 = 2
N = 1
# Terrnary Opererator
count1 = 0 if count == N else N + 1
print(count1)

fruit = 'Apple'
isApple = True if fruit == 'Apple' else False
print(isApple)

score = 100
grade = 'A' if score >= 90 else 'B' if score >= 80 else 'C' if score >= 70 else 'D' if score >= 60 else 'F'
print(grade)