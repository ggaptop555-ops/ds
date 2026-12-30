"""비교와 논리
"""

점수 = int(input("몇점이신가요 : "))
출석 = int(input("출석 일수 : "))

print(점수 >= 60)
print(점수 == 75)
print(점수 != 75)
print(60 <= 점수 < 90)

print()
print(점수 >= 60 and 출석 >= 20)
print(점수 >=60 or 출석 >= 20)
print(not (점수 >= 60))

결과 = 점수 >= 60
print("결과 =", int(점수), ". 자료형 =", type(결과.__name__))