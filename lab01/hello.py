name = input("Как тебя зовут?")
birth = int(input("В каком году ты родилась ?"))

current_year = 2026
age = current_year - birth

print(f"Привет, {name}!")
print(f"В конце {current_year} года тебе будет {age} лет.")