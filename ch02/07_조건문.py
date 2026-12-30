"""챕터 02 - if elif else
"""

점수 = int(input("점수 :"))

if 점수 >= 90: 
    등급 = "A"
elif 점수 >= 80:
    등급 = "B"
elif 점수 >= 70:
    등급 = "C"
else:
    등급 = "D"

print(f"{점수}점 -> {등급}")