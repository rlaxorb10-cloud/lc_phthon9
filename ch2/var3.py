name = "Tony"
age = 30
print("이름:", name)
print("나이:", age)
 

print("이름:", name, ", 나이:", age, "입니다")
# f-string이라고 해요. 문자열 안에 변수의 값을 바로 끼워 넣는 방법입니다.
print(f"이름: {name} , 나이: {age} 입니다")
print("이름: " + name + " , 나이: " + str(age) + " 입니다")

print(type(age))

# \n : 줄바꿈
print("첫 번째 줄\n두 번째 줄\n세 번째 줄")

# \" : 문자열 안에서 따옴표 출력
print(f"\"이름\": {name} , 나이: {age} 입니다")


s = "Hello Python"
print(s[0:5]) # Hello : 0번부터 5번 앞까지
print(s[6:]) # Python : 6번부터 끝까지
print(s[:5]) # Hello : 처음부터 5번 앞까지
print(s[-6:]) # Python : 뒤에서 6번째부터 끝까지
print(s[:]) # Hello Python : 전체
print(s[:-1]) # Hello Pytho : 마지막 글자만 빼고
print(s[::2]) # HloPto : 0번부터 두 칸씩
print(s[1::2]) # el yhn : 1번부터 두 칸씩
print(s[::-1]) # nohtyP olleH : 거꾸로

s = "  Hello Python  "
print(s.strip()) # 양쪽 공백 제거
print(s.strip().upper()) # 대문자로
print("a,b,c".split(",")) # 나누기
print("-".join(["a", "b", "c"])) # 합치기
print("banana".replace("a", "o")) # 바꾸기
print("banana".count("a")) # 개수
print("banana".find("n")) # 처음 나오는 위치 (없으면 -1)
print("robot.py".endswith(".py")) # 끝나는 글자 확인

hour, minute = "09:30".split(":")
print(hour) # 09
print(minute) # 30