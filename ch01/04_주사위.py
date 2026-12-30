"""무작위 시드
"""

import random # 난수 생성 표준 라이브러리 모듈

random.seed(7)

결과 = [random.randint(1, 6) for _ in range(10)]
print("10번 굴림:", 결과)
print("6이 나온 회수:", 결과.count(6)) # .-> 안에서 / 결론 : 6을 세라. 결과 안에서