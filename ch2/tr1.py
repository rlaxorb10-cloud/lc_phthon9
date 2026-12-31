#실습

#실습 1. 자료형 맞히기
#• 결과를 먼저 예상해 적은 뒤, 실행해서 확인하세요.///
print(type(10))  #int
print(type("10")) #str
print(type(3.0)) #float
print(type(True)) #bool
print(type(None))  #nonetype

#실습 2. 잘못된 변수 이름 고치기
#• 아래 네 줄은 모두 오류가 납니다. 이유를 말하고 올바른 이름으로 고치세요.
#2robot = "AMR-02"
#my-name = "Tony"
#class = "A반"
#battery level = 80

robot = ("AMR_02") #앞자리 숫자
my_name = "Tony" #언더라인으로 수정
class_name = "A반" #함수명 사용금지
batterylevel = 80 #공백 안됨

#실습 3. 변수에 담긴 주소 따라가기
#• 실행하지 않고 결과를 예상하세요. x, y, z가 가리키는 값을 한 줄씩 그림으로 그려 보세요.

x = 5
y = x
x = 7
z = y
y = 1
print(x, y, z)

#실습 4. f-string으로 자기소개
#• 이름, 나이, 키를 변수에 담고, print 한 번으로 아래처럼 세 줄을 출력하세요.
이름: Tony
나이: 30
키: 175.5cm

name="tony"
age="30"
high="175.5"
print(f"이름:{name},\n나이:, {age},\n 키:{high}")

#실습 5. 로봇 번호 나누기
#• 슬라이싱을 사용해 아래 네 가지를 출력하세요.
#robot_id = "AMR-2026-007"

# 1) 종류 : AMR
print
# 2) 연도 : 2026
# 3) 번호 : 007 (음수 번호 사용)
# 4) 거꾸로 : 700-6202-RMA

