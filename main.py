print("=== الآلة الحاسبة بتاعتي ===")

while True:
    n1 = input("اكتب اول رقم او اكتب خروج عشان تقفل: ")

    if n1 == "خروج":
        print("شكرا انك استخدمت الآلة بتاعتي")
        break

    num1 = float(n1)
    num2 = float(input("اكتب تاني رقم: "))
    op = input("اكتب + او - او * او / : ")

    if op == "+":
        print("الناتج = ", num1 + num2)
    elif op == "-":
        print("الناتج = ", num1 - num2)
    elif op == "*":
        print("الناتج = ", num1 * num2)
    elif op == "/":
        if num2 == 0:
            print("مينفعش تقسم على صفر")
        else:
            print("الناتج = ", num1 / num2)
    else:
        print("اكتب علامة صح، + او - او * او /")

    print("--------------------")
