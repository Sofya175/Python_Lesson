# Пользователь вводит число
num = int(input('Введите целое число:'))

if num % 2 == 0:# Возращает (True) 
    print('Число', num,'- четное')
else: # Если if выше не выполнился (False)
    print('Число', num,'- нечетное')

# 0 - False
# INF < 0 < INF - True
# "или"" - False
if num % 2:# Возращает (True) 
    print('Число', num,'- нечетное')
else: # Если if выше не выполнился (False)
    print('Число', num,'- четное')

"""# Заглушка
text = input('Введите любой текст:')
if text:
    pass # Заглушка
else:
    pass

print('Продолжение...')
"""

text = input('Введите любой текст:')
if text:
    print('Вы ввели "' + text + "")
else:
    print('Вы ничего не ввели')

text = input('Введите любой текст:')
if len(text) != 0:
    print('Вы ввели "' + text + "")
else:
    print('Вы ничего не ввели')

