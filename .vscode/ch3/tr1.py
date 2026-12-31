# 비교연산자
y = 5
print(y > 3) # True
print(y == 5) # True

# 논리연산자
age = 20
student = True
 
print(age >= 19 and student) # True
print(age < 19 or student) # True
print(not student) # False

# 식별연산자
a = [1, 2]
b = a
c = [1, 2]

print(a == c) # True : 내용이 같은가
print(a is c) # False : 주소가 같은가
print(a is b) # True