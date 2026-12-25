


import random
tasadof=["1","2","3","4","5"," 6","7","8"]
while True:
    print("welcome")
    while True:
        menu_baze=input("1.shoro          2.exit :")
        match menu_baze:
            case "1":
                menu_baze_shoro=input("1.chap       2.raset        3.bala       4.payen        5.chap bala       6.payen chap       7.payen raset     8.bala raset :")
                match menu_baze_shoro:
                    case "1":
                        
                        entekhab=random.choice(tasadof)
                        if entekhab==menu_baze_shoro:
                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be chap rafted")
                            continue
                    case "2":
                        entekhab=random.choice(tasadof)
                        if entekhab==menu_baze_shoro:
                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be raset rafted")
                            continue
                    case "3":
                        entekhab=random.choice(tasadof)
                        
                        if entekhab==menu_baze_shoro:
                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be bala rafted")
                            continue
                    case "4":
                        entekhab=random.choice(tasadof)
                        if entekhab==menu_baze_shoro:
                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be payen rafted")
                            continue
                    case "5":
                        entekhab=random.choice(tasadof)
                        if entekhab==menu_baze_shoro:
                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be chap bala rafted")
                            continue
                    case "6":
                        entekhab=random.choice(tasadof)
                        if entekhab==menu_baze_shoro:
                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be payen chap rafted")
                            continue
                    case "7":
                        entekhab=random.choice(tasadof)
                        if entekhab==menu_baze_shoro:
                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be payen raset rafted")
                            continue
                    case "8":
                        entekhab=random.choice(tasadof)
                        
                        
                        if entekhab==menu_baze_shoro:

                            print("shoma tasadof karded")
                            continue
                        else:
                            print("be bala raset rafted")
                            continue
            case "2":
                break
