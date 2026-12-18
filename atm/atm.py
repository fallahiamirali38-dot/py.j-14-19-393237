




mojode_hesab=5000000
shor_dart_jadid=7291
cart_jadid=0

while True:
    print("welcome")
    menu_atm=input("1.moshahede_mojodi     2.varez     3.bardasht      4.entghal       5.exit :")
    match menu_atm:

        case"1":
            print(mojode_hesab)
            continue
        case"2":
            varez=int(input("mablagh mord nazar ra vared koned :" ))
            mojode_hesab+=varez
            print(f"mablagh{varez}be hesab shoma neshst.\nmojode hesab shoma{mojode_hesab}")
            continue 
        case"3":
            bardasht=int(input("mablagh mord nazar ra vared koned :"))
            if bardasht>mojode_hesab:
                print("mojodw kafe nest")
            else:
                mojode_hesab-=bardasht
                print(f"mablagh{bardasht}az hesab shoma bardasht shod.\nmojode hesab shoma{mojode_hesab}")
                continue
        case"4":
            shomar_dart=int(input("shomare hesab ra vared kond\n 4 ragham bashad :"))
            if shomar_dart!=7291:
                print("shomar kart eshtebah ast")
                continue
            else:
                if shomar_dart==shor_dart_jadid:
                    mablagh=int(input("mablagh ra vared koned :"))
                    if mablagh>mojode_hesab:
                        print("mojode nadarad")
                        continue
                    else:
                        mojode_hesab-=mablagh
                        cart_jadid+=mablagh
                        print(f"entghl ba movafagheyat anjam shod\n va az mojode hesab shoma {mablagh} kam shod \n va {cart_jadid} enteghal vaft \n mojode shoma {mojode_hesab} ")
                        continue
        case"5":
            break
        case _:
            print("dorost bezan")
            continue
            