
s = """
Налево пойдешь - вольну-влю обретешь,
Налево пойдешь - сыт весел будешь,
Коли прямо пойдешь - то друзей себе найдешь.
"""
print(s)
choice = input('L - налево,  R - направо, D - прямо: ')

if choice == 'L' or choice == 'I'\
    or choice == 'д' or choice == 'Д':
    print('Вольная воля!')
elif choice == 'R' or choice == 'r'\
    or choice == 'к' or choice == 'К':
     print('Сыт и весел!')
elif choice == 'D' or choice == 'd'\
    or choice == 'В' or choice == 'в':
     print('Друзей обретешь')
else:
     print('Ты ошибся')
