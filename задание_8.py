print("Здравствуйте! Как вас зовут?")

name_user = input()

print("Очень приятно", f"{name_user}!", "Меня зовут Марк.")

print("Сколько вам лет?")

age_user = int(input())
mark_age = 81

if age_user < mark_age:
    diff = mark_age - age_user
    print(f"Да, {name_user}, я старше вас на {diff} лет.")

elif age_user > mark_age:
    diff = age_user - mark_age
    print(f"Да, {name_user}, вы страше меня на {diff} лет.")

print("Вам нравится программировать?")

answer_user = input()

if answer_user.lower() == "да":
    print("Превосходно! Уверен, у Вас получится написать множество полезных и хороших программ.")
elif answer_user.lower() == "нет":
    print("Жаль. Я думал, вы сможете написать интересную программу для меня.")


