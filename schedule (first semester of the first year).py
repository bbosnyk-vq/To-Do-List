import json
import os
tasks = []
required_keys = {"tytul", "data", "godzina", "miejsce", "priorytet", "notatki"}
exit_button = True
menu_button = True
def check(file_copy):
    user_priorities = []
    if isinstance(file_copy,list):
        for element in file_copy:
            if isinstance(element, dict):
                if set(element.keys()) == required_keys:
                    
                    title_copy = element['tytul']
                    if not isinstance(title_copy, str) or title_copy.strip() == '':
                        return 1
                    time_copy = element['godzina']
                    if not isinstance(time_copy, str):
                        return 1
                    if  len(time_copy) != 5 or time_copy[2] != ':' or not (0 <= int(time_copy[:2]) <= 23) or not (0 <= int(time_copy[3:]) <= 59):
                        return 1
                    date_copy = element['data'] 
                    if not isinstance(date_copy, str):
                        return 1
                    if len(date_copy) != 10 or not (1 <= int(date_copy[:2]) <= 31) or not (1 <= int(date_copy[3:5]) <= 12) or not int(date_copy[6:10]):
                        return 1
                    prio_copy = element['priorytet']
                    if not isinstance(prio_copy, (int)) or prio_copy in user_priorities:
                        return 1
                    user_priorities.append(prio_copy)
        return 4                 
def existing_file():
    global username_to_file
    global tasks
    username_to_file = input(r'Wpisz pełną ścieżkę do pliku (np. D:\IT\project\tasks.json): ')
    if os.path.isfile(f'{username_to_file}'):
        with open(f"{username_to_file}", "r", encoding="utf-8") as fil:
            content = fil.read().strip()
            if content == '':
                tasks = []
            else:
                try:
                    tasks = json.loads(content)
                except json.JSONDecodeError:
                    return 3
            if check(tasks) == 4:
                return 4
            else:
                return 1
    else:
        return 2
        
def new_file():
    with open(f"{username_to_file}", "w", encoding="utf-8") as file:
        json.dump([], file, ensure_ascii=False, indent=4)

def save_file():
    with open(f"{username_to_file}", "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)
 
def exit():
    global exit_button
    exit_button = False
     
def control_under_display(display_tasks):
    global tasks
    while True:
        user_navigation = input('''
0 - zapisać sortowanie
naciśnij Enter, aby powrócić do menu głównego bez zmian ''')
        print()
        if user_navigation == '0':
            tasks = display_tasks
            break
        elif user_navigation == '':
            break
        else:
            print(f'napisz poprawnie, a nie {user_navigation}\n')
            print()
              
while menu_button:
        first_navigation = '''
┌──────────────────────────────┐
│       pierwsze menu          │
│ 1 - utwórz nowy plik         │
│ 2 - otwórz plik              │
│ 3 - wyjść z programu         │
└──────────────────────────────┘
'''
        print(first_navigation)
        user_first = input('Napisz liczbę, patrząc na czynność, którą chcesz wykonać: ')
        print()
        if len(user_first) == 0:
            print('To pole nie może pozostać puste\n')
            continue
        try:
            user_first = int(user_first) 
            if 0 < user_first < 4:
                if user_first == 1:
                    username_to_file = input('Wpisz nazwę pliku(___.json):\n')
                    new_file()
                    menu_button = False
                    print('plik został utworzony')
                elif user_first == 2:
                    while True:
                        results = existing_file()
                        if results == 4:
                            menu_button = False
                            print('plik został otwarty')
                            break
                        if results == 1:
                            print('Zawartość pliku nie spełnia naszych wymagań\n')
                        elif results == 2:
                            print('System nie znalazł takiego pliku\n')
                        elif results == 3:
                            print('Plik istnieje, ale nie jest poprawnym JSON\n')
                        button_menu1_exit = True
                        return_to_main_menu = False
                        print()
                        while button_menu1_exit:
                            print('''
┌───────────────────────────────┐
│ 13 - spróbować jeszcze raz    │
│ 14 - powrót do pierwszego menu│
└───────────────────────────────┘
''' )
                            user_file = input('Napisz liczbę, patrząc na czynność, którą chcesz wykonać: ')
                            try:
                                user_file = int(user_file)
                                if user_file == 13:
                                    break
                                elif user_file == 14:
                                    button_menu1_exit = False
                                    return_to_main_menu = True
                                else:
                                    print('Nie mamy takiej funkcji, spróbuj ponownie\n')
                            except ValueError:
                                print(f'Wpisz liczbę, a nie {user_file}\n')
                        if return_to_main_menu:
                            break
                elif user_first == 3:
                    exit()
                    print('Dziękujemy za korzystanie z programu')
                    menu_button = False
            else:
                print('Nie mamy takiej funkcji, spróbuj ponownie\n')
        except ValueError:
            print(f'Wpisz liczbę, a nie {user_first}')

def add():
    task = {
    "tytul": '',
    "data": '',
    "godzina": '',
    "miejsce": '',
    "priorytet": '',
    "notatki": ''
    }
    while True:
        name = input('Napisz tytuł notatki: ')
        if len(name) == 0:
            print('\033[31m' + 'wymagane pole' + '\033[0m')
            continue
        else:
            break
    print()
    task['tytul'] = name
    while True:
        date = input('wpisz datę w formacie DDMMRR(8 cyfr):\nnaciśnij Enter, jeśli chcesz pozostawić to pole puste ')
        if len(date) == 8:
            try:
                day = int(date[:2])
                month = int(date[2:4])
                year = int(date[4:8])
                clear_day = date[:2]
                clear_month = date[2:4]
                if 0 <= day <= 31 and 0 <= month <= 12:
                    task['data'] = f'{clear_day}.{clear_month}.{year}'
                    print()
                    break
                elif not (0 <= day <= 31):
                    print(f'Napisz poprawnie dzień, a nie {day}')
                elif not (0 <= month <= 12):
                    print(f'Napisz poprawnie miesiąc, a nie {month}')
            except ValueError:
                print(f'Podaj datę zgodnie z warunkiem, a nie {date}')
        elif len(date) == 0:
            print()
            break
        else:
            print(f'Podaj datę zgodnie z warunkiem, a nie {date}')
    while True:
        hour = input('Podaj godzinę, w formacie (czterocyfrowej liczbie) HHMM\nnaciśnij Enter, jeśli chcesz pozostawić to pole puste ')
        if len(hour) == 4:
            try:
                hours = int(hour[:2])
                minutes = int(hour[2:])
                clear_hours = hour[:2]
                clear_minutes = hour[2:]
                if 0 <= hours <= 23 and 0 <= minutes <= 59:
                    task['godzina'] = f'{clear_hours}:{clear_minutes}'
                    print()
                    break
                elif not (0 <= hours <= 23):
                    print(f'Napisz poprawnie godzinę zgodnie z warunkiem, a nie {hours}')
                elif not (0 <= minutes <= 59):
                    print(f'Napisz poprawnie minuty, a nie {minutes}')
            except ValueError:
                print(f'Podaj liczbę zgodnie z warunkiem, a nie {hour}')
        elif len(hour) == 0:
            print('\033[31m' + 'wymagane pole' + '\033[0m')
            continue
        else:
            print(f'Podaj liczbę zgodnie z warunkiem, a nie {hour} ')     
    while True:
        place = input('Wpisz miejsce\nnaciśnij Enter, jeśli chcesz pozostawić to pole puste ')
        if place.strip() == '':
            print()
            break
        has_letter = False
        for c in place:
            if c.isalpha():
                has_letter = True
                break  
        if not has_letter:
            print("Miejsce musi zawierać przynajmniej jedną literę!")
            continue
        task["miejsce"] = place
        print()
        break
    while True:
        list_priorytetów = []
        if len(tasks) == 0 and not list_priorytetów:
            print('Ponieważ wcześniej nie było żadnych zadań, możesz wprowadzić priorytet, jaki chcesz.')
            priority = input('Wpisz priorytet, tylko liczbą\nnaciśnij Enter, jeśli chcesz pozostawić to pole puste ')
        elif len(tasks) != 0:
            numer_pustych = 0
            for słownik1 in tasks:
                if słownik1['priorytet'] == '':
                    print(f'Zadania pod tytułem: \033[32m{słownik1['tytul']}\033[0m\nnie ma priorytetu')
                    numer_pustych += 1
            for słownik2 in tasks:
                if słownik2['priorytet'] != '':
                    print(f'Zadania pod tytułem: \033[32m{słownik2['tytul']}\033[0m\nma priorytet: {słownik2['priorytet']}')
                    list_priorytetów.append(słownik2['priorytet'])
            if len(list_priorytetów) == 1:
                print(f'teraz najwyższy priorytet: {min(list_priorytetów)}, ponieważ jest tylko jeden')
            elif len(list_priorytetów) > 1:
                print(f'teraz najwyższy priorytet: {min(list_priorytetów)}\nnajniższy priorytet: {max(list_priorytetów)}')
            if len(tasks) == numer_pustych:
                print('Ponieważ wcześniej nie wskazano żadnego priorytetu, możesz wpisać dowolny')
            priority = input('Wpisz priorytet, tylko całą liczbą dodatnią:\nnaciśnij Enter, jeśli chcesz pozostawić to pole puste ')
            
                
        if len(priority) == 0:
            print()
            break
        try:
            priority = int(priority)
            is_used = False
            for prio in tasks:
                if prio['priorytet'] == priority:
                    is_used = True
                    print()
                    break
            if is_used:
                print('Ten priorytet jest już zajęty! Wybierz inny')
                continue
            task['priorytet'] = priority
            break
        except ValueError:
            print(f'Napisz priorytet liczbą, a nie {priority}')
    print()
    notat = input('Napisz swoje notatki\nnaciśnij Enter, jeśli chcesz pozostawić to pole puste ')
    task['notatki'] = notat
    print()
    return task           

def hours_key(task_item):
    if task_item['godzina']:
        h, m = map(int, task_item['godzina'].split(':'))
        return h*60 + m
    else:
        return float('inf')
    
def date_key(task_item):
    if task_item['data']:
        day, month, year = map(int, task_item['data'].split('.'))
        return (year, month, day)
    else:
        return (9999, 12, 31)
    
def priorytet_key(task_item):
    if task_item['priorytet']:
        number_pr = task_item['priorytet']
        return number_pr
    else:
        return float('inf')
    
def show():
    global tasks
    global user_show
    numer_zad = 0
    print()
    if user_show == 9:
        for t in tasks:
            numer_zad +=1
            print(f'Zadania {numer_zad}')
            for key in t:
                print(key, t[key])
            print()
    elif user_show == 10:
        display_tasks = sorted(tasks, key=hours_key)
        for t in display_tasks:
            numer_zad += 1
            print(f'Zadanie {numer_zad}:')
            for key in t:
                print(f'{key}: {t[key]}')
            print()
        control_under_display(display_tasks)
    elif user_show == 11:
        display_tasks = sorted(tasks, key=date_key)
        for t in display_tasks:
            numer_zad += 1
            print(f'Zadanie {numer_zad}:')
            for key in t:
                print(f'{key}: {t[key]}')
            print()
        control_under_display(display_tasks)
    elif user_show == 12:
        display_tasks = sorted(tasks, key=priorytet_key)
        for t in display_tasks:
            numer_zad += 1
            print(f'Zadanie {numer_zad}:')
            for key in t:
                print(f'{key}: {t[key]}')
            print()
        control_under_display(display_tasks)

while exit_button == True:
        main_navigation = '''
┌──────────────────────────────────┐
│           menu główne            │
│ 4 - dodawanie informacji         │
│ 5 - wyświetlanie informacji      │
│ 6 - usuwanie jakiegoś zadania    │
│ 7 - wyjść z programu i zapisać   │
│ 8 - wyjść z programu bez zapisu  │
└──────────────────────────────────┘

'''
        print(main_navigation)
        while True:
            user_main = input('Napisz liczbę, patrząc na czynność, którą chcesz wykonać: ')
            print()
            if len(user_main) == 0:
                print('To pole nie może pozostać puste\n')
                continue
            try:
                user_main = int(user_main) 
                if 3 < user_main < 9:
                    break
                else:
                    print('Nie mamy takiej funkcji, spróbuj ponownie\n')
            except ValueError:
                print(f'Wpisz liczbę, a nie {user_main}\n')
        if user_main == 4:
            new_task = add()
            tasks.append(new_task)
        elif user_main == 5:
            if not tasks:
                print("Brak zadań.")
                continue
            else:
                print('''
┌─────────────────────────────────────────────┐
│ 9 - po prostu wyświetlić                    │
│sortować i wyświetlić:                       │
│10 - według godziny                          │
│11 - według daty                             │
│12 - według priorytetu                       │
└─────────────────────────────────────────────┘
''')
                print()
                while True:
                    user_show = input('Napisz liczbę, patrząc na czynność, którą chcesz wykonać: ')
                    print()
                    try:
                        user_show = int(user_show)
                        if 8 < user_show < 13:
                            show()
                            break
                        else:
                            print('Nie mamy takiej funkcji, spróbuj ponownie\n')
                    except ValueError:
                        print(f'Wpisz liczbę, a nie {user_show}\n')
        elif user_main == 6:
            if not tasks:
                print("Brak zadań.")
                continue
            else:
                numer_zadan = 0
                for t in tasks:
                    numer_zadan +=1
                    print(f'Zadania {numer_zadan}')
                    for key in t:
                        print(key, t[key])
                    print()
                while True:
                    print()
                    user_delate = input('Wpisz numer zadania, które chcesz usunąć z programu: ')
                    try:
                        user_delate =  int(user_delate)
                        if (1 <= user_delate <= numer_zadan):
                            tasks.pop(user_delate - 1)
                            print(f'Zadanie {user_delate} zostało usunięte.\n')
                            break
                        else:
                            print('Nie ma takiego zadania, spróbuj ponownie')
                    except ValueError:
                        print(f'Wpisz liczbę, a nie {user_delate}')
        elif user_main == 7:
            save_file()
            print('Dziękujemy za korzystanie z programu')
            exit_button = False
            menu_button = False
        elif user_main == 8:
            print('Dziękujemy za korzystanie z programu')
            exit_button = False
            menu_button = False
   
   