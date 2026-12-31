"""한빛시네마 매표기
"""
선택 = 0
구분 = ["경로", "일반", "청소년", "어린이", "영유아"]
금액 = 0
시간 = "0"
조조 = 0

while True:

    나이 = int(input("나이를 입력해주세요 : ").strip())

    if 나이 < 0 or 나이 > 120:
        continue

    if 나이 > 64:
        구분 = "경로"
        금액 = 6000
    elif 나이 > 18:
        구분 = "일반"
        금액 = 12000
    elif 나이>= 13:
        구분 = "청소년"
        금액 = 9000
    elif 나이 > 6:
        구분 = "어린이"
        금액 = 7000
    else:
        구분 = "영유아"
        금액 = 0

    break


while True:
    print("==현재 상영 중인 영화 정보==")
    print("06시~08시 : 영화 A - 선택하기 [1]")
    print("10시~12시 : 영화 A - 선택하기 [2]")
    print("종료하기 - 선택하기 [0]")
    선택 = int(input("관람하실 시간대를 선택해주세요 : ").strip())

    if 선택 == 1:
        시간 = "06"
        조조 = 금액 - int(금액 * 0.8)
        break
    elif 선택 == 2:
        시간 = "10"
        break
    elif 선택 >= 3:
        print("올바른 숫자를 기입해주세요")
    else:
        print("종료합니다")
        exit()

while True:

    print("정보를 확인해주세요")
    print(f"{나이}, {구분}, {시간} {금액}")
    print("결제를 원하시면 1, 아니시라면 0을 입력해주세요")
    결제 = int(input("결제하시겠습니까? : ").strip())


    if 결제 == 0:
        print("종료합니다")
        break

    elif 결제 == 1 and 선택 == 1:
        print("감사합니다")
        print("=" * 20)
        print(f"|{'한빛시네마 입장권':^10}|")
        print("-" * 20)
        print(f"관람객      : {구분} ({나이}세)")
        print(f"상영 시각   : {시간}")
        print(f"기본 요금   : {금액:,}원")
        금액 = 금액 - 조조
        print(f"조조 할인   : {조조}원")
        print("-" * 20)
        print(f"결제 금액   : {금액:,}원")
        print("=" * 20)
        break
    elif 결제 == 1 and 선택 == 2:
        print("감사합니다")
        print("=" * 20)
        print(f"|{'한빛시네마 입장권':^10}|")
        print("-" * 20)
        print(f"관람객      : {구분} ({나이}세)")
        print(f"상영 시각   : {시간}")
        print(f"기본 요금   : {금액:,}원")
        print("조조 할인   : 0")
        print("-" * 20)
        print(f"결제 금액   : {금액:,}원")
        print("=" * 20)
        break
    else:
        continue
