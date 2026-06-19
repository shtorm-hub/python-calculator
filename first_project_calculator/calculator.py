def calculate(num1, num2, operation):
    if operation == "+":
        return num1 + num2
    elif operation == "-":
        return num1 - num2
    elif operation == "*":
        return num1 * num2
    elif operation == "**":
        return num1 ** num2
    elif operation == "/":
        if num2 == 0:
            return "0-ге бөлуге болмайды!"
        else:
            return num1 / num2
    else:
        raise ValueError("Қате операция :( Қайтадан таңдап көр <з")
        

def check_retry(retry):
    if retry in ["n", "no", "ж", "жоқ"]:
        return 0
    elif retry in ["y", "yes", "и", "иа"]:
        return 1
    elif retry == "h":
        return -1
    else:
        print("Қате енгізу!!!")
        return None
    
def status_history(history, user_status):
    if user_status == 1:
        history.clear()
        print("История тазаланды")
        return 0
    if user_status == 2:
        return 1

history = []

print("Сәлем алдымен екі сан енгіз")

while True:

    try:
        num1 = float(input("Бірінші сан енгіз:"))
        num2 = float(input("Екінші сан енгіз:"))
    except ValueError:
        print("Қате сан енгізілді, қайта жазып көр :)")
        continue
    print("Бұл сандармен не істегің келеді? Керек операцияны жаз:")
    print("+. Қосу")
    print("-. Азайту")
    print("*. Көбейту")
    print("/. Бөлу")
    print("**. дәрежесі")
    try:
        operation = input("Операцияны таңда:")
        result = calculate(num1, num2, operation)
    except ValueError:
        print("Қате операция таңдалды, қайта көріңіз")
        continue
    print(f"{num1} {operation} {num2} = {result}")
    
    history.append(f"{num1} {operation} {num2} = {result}") 

    print("Тағы есптер бар ма? (Иа/Жоқ): (История қарау үшін h-енгіз)")
    
    user_choice = check_retry(input().lower())
    
    if user_choice == 1:
        continue
    elif user_choice == 0:
        break
    elif user_choice == -1:
        for i in history:
            print(i)
    
    while True:
        print("Қосымша операциялар")

        print("1. Историяны тазалау")
        print("2. Әлі ештеме таңдамау")
        try:
            user_status = status_history(history, int(input("Қосымша операция таңда: ")))
        except ValueError:
            print("Қате енгізу қайта таңда")
            continue

        if user_status in [0, 1]:
            break
        
