"""input의 반환
"""

값 = input("나이: ") # input = 항상 문자열

print("입력값 : ", repr(값)) # repr() - 문자열이면 ""까지 출력
print("저료형 : ", type(값).__name__)
print("길이 : ", len(값))
print()
print("문자열로 더한 결과 : ", 값 + "1")
if type(값).__name__ == str:
    print("정수로 더한 결과 : ", len(값) + 1)
else:
    print("정수로 더한 결과 : ", int(값) + 1)