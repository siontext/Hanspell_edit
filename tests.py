from hanspell import spell_checker


# 예시문장
text = "안녕 하세요. 저는 한국인 입니다. 이 문장은 한글로 작성됬습니다. 이거 웨안되?"


# 맞춤법 검사
result = spell_checker.check(text)


# 맞춤법 확인
print("원본 :", result.original)
print("교정 :", result.checked)