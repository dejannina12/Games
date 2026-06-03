import time
import random
import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def line():
    print("-" * 60)

def intro():
    clear_screen()
    line()
    slow_print("MIRE SE ERDHE NE AVENTUREN E PYTHON-it 🐍")
    line()
    time.sleep(1)

    slow_print("""
Ti je nje programues i ri qe sapo ke hapur laptopin.
Papritur, ekrani fillon te ndriçoje dhe shfaqet nje mesazh misterioz:

"Vetem ai qe di te marre vendime te zgjuara mund te dale nga ky sistem..."
""")
    time.sleep(1)

def get_player_name():
    name = input("Shkruaj emrin tend: ")
    if name.strip() == "":
        name = "Programuesi Misterioz"
    return name

def choose_path():
    line()
    print("Para teje shfaqen 3 opsione:")
    print("1. Te hysh ne nje folder te quajtur 'SECRET_FILES'")
    print("2. Te hapesh nje program te panjohur")
    print("3. Te fikesh laptopin menjehere")
    line()

    choice = input("Zgjidh 1, 2 ose 3: ")
    return choice

def secret_files(name):
    clear_screen()
    slow_print(f"{name}, ti vendose te hysh te folderi SECRET_FILES...")
    time.sleep(1)

    files = ["passwords.txt", "mission.pdf", "python_key.py", "virus.exe"]
    slow_print("Brenda folderit ndodhen disa file:")
    
    for file in files:
        print(f"- {file}")
        time.sleep(0.5)

    line()
    print("Cilin file do te hapesh?")
    print("1. passwords.txt")
    print("2. mission.pdf")
    print("3. python_key.py")
    print("4. virus.exe")
    line()

    choice = input("Zgjidh 1-4: ")

    if choice == "1":
        slow_print("\nHape passwords.txt...")
        slow_print("Brenda shkruhet: 'Fjalekalimi eshte: PYTHON123'")
        return "password"
    elif choice == "2":
        slow_print("\nHape mission.pdf...")
        slow_print("Dokumenti thote: 'Misioni yt eshte te gjesh çelesin e sistemit.'")
        return "mission"
    elif choice == "3":
        slow_print("\nHape python_key.py...")
        slow_print("Programi gjeneron nje çeles sekret...")
        key = random.randint(1000, 9999)
        slow_print(f"Çelesi yt sekret eshte: {key}")
        return "key"
    elif choice == "4":
        slow_print("\nOh jo! Hape virus.exe 😱")
        slow_print("Sistemi u bllokua per disa sekonda...")
        time.sleep(2)
        slow_print("Fatmiresisht ishte vetem nje simulim.")
        return "virus"
    else:
        slow_print("Zgjedhje e pavlefshme.")
        return "invalid"

def unknown_program(name):
    clear_screen()
    slow_print(f"{name}, ti hape programin e panjohur...")
    time.sleep(1)

    slow_print("""
Programi thote:

'Per te vazhduar, duhet te zgjidhesh nje enigme.'
""")

    questions = [
        {
            "question": "Cila gjuhe perdoret per kete script?",
            "answer": "python"
        },
        {
            "question": "Sa bejne 5 + 7?",
            "answer": "12"
        },
        {
            "question": "Cili komand perdoret per te shfaqur tekst ne Python?",
            "answer": "print"
        }
    ]

    score = 0

    for q in questions:
        line()
        print(q["question"])
        user_answer = input("Pergjigjja: ").lower().strip()

        if user_answer == q["answer"]:
            slow_print("Sakte ✅")
            score += 1
        else:
            slow_print(f"Gabim ❌ Pergjigjja e sakte ishte: {q['answer']}")

    line()
    slow_print(f"Rezultati yt: {score}/{len(questions)}")

    if score == len(questions):
        slow_print("Shkelqyeshem! Ti fitove akses te plote.")
        return "win"
    elif score >= 1:
        slow_print("Jo keq. Sistemi te lejon te vazhdosh, por me kujdes.")
        return "partial"
    else:
        slow_print("Sistemi nuk te beson ende.")
        return "lose"

def shutdown_laptop(name):
    clear_screen()
    slow_print(f"{name}, ti vendose ta fikesh laptopin...")
    time.sleep(1)

    slow_print("Por laptopi nuk fiket.")
    slow_print("Ne ekran shfaqet nje mesazh:")
    slow_print("'Nuk mund te largohesh kaq lehte...'")
    time.sleep(1)

    return "trapped"

def final_stage(name, result):
    clear_screen()
    line()
    slow_print("FAZA FINALE")
    line()

    if result == "password":
        slow_print(f"{name}, ti gjete fjalekalimin sekret.")
        password = input("Vendos fjalekalimin per te dale nga sistemi: ")

        if password == "PYTHON123":
            slow_print("Fjalekalim i sakte ✅")
            slow_print("Sistemi u hap. Ti fitove!")
        else:
            slow_print("Fjalekalim i gabuar ❌")
            slow_print("Sistemi mbetet i bllokuar.")

    elif result == "key":
        slow_print(f"{name}, çelesi sekret te ndihmoi te hapesh sistemin.")
        slow_print("Ti fitove me sukses ✅")

    elif result == "mission":
        slow_print(f"{name}, ti lexove misionin por nuk gjete çelesin.")
        slow_print("Je afer fitores, por te duhet te kerkosh me shume.")

    elif result == "virus":
        slow_print(f"{name}, pas virusit sistemi u be i paqendrueshem.")
        slow_print("Ti arrite te shpetosh, por humbe disa te dhena.")

    elif result == "win":
        slow_print(f"{name}, ti i zgjidhe te gjitha enigmat.")
        slow_print("Sistemi te njohu si mjeshter te Python-it 🐍")
        slow_print("Fitore e plote ✅")

    elif result == "partial":
        slow_print(f"{name}, ti kalove me veshtiresi.")
        slow_print("Nuk ishte perfekte, por ia dole.")

    elif result == "lose":
        slow_print(f"{name}, sistemi nuk te lejoi te vazhdosh.")
        slow_print("Provo perseri dhe meso pak me shume Python.")

    elif result == "trapped":
        slow_print(f"{name}, laptopi nuk u fik.")
        slow_print("Ndonjehere shmangia nuk eshte zgjidhje 😄")

    else:
        slow_print("Nuk ndodhi asgje. Zgjedhja ishte e paqarte.")

    line()
    slow_print("Faleminderit qe luajte kete mini loje ne Python!")
    line()

def main():
    intro()
    name = get_player_name()

    clear_screen()
    slow_print(f"Pershendetje, {name}!")
    slow_print("Aventura jote sapo filloi...")
    time.sleep(1)

    choice = choose_path()

    if choice == "1":
        result = secret_files(name)
    elif choice == "2":
        result = unknown_program(name)
    elif choice == "3":
        result = shutdown_laptop(name)
    else:
        slow_print("Nuk zgjodhe nje opsion te sakte.")
        result = "invalid"

    time.sleep(1)
    final_stage(name, result)

main()
