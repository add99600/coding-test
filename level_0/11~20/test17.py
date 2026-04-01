str = input()

result = ''
for i in str:
    if i == i.upper():
        result += i.lower()
    else:
        result += i.upper()

print(result)