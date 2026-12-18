



tabagh=0

while True:
    print("welcome")
    while True:
        menu_asansor=input("1.entkhabe tabagh          2.namayesh tabagh feli           3.bazgasht be tabaghey 0         4.exit :")
        match menu_asansor:
            case "1":
                menu_asansor_tabaghat=int(input("tabaghy chand mekhay bery az beyn 1 ta 10"))
                match menu_asansor_tabaghat:
                    case "1":
                        tabagh+=1
                        print("shoma dar tabagh 1 hasted")
                        continue
                    case "2":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 2 hasted")
                        continue
                    case "3":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 3 hasted")
                        continue
                    case "4":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 4 hasted")
                        continue
                    case "5":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 5 hasted")
                        continue
                    case "6":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 6 hasted")
                        continue
                    case "7":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 7 hasted")
                        continue
                    case "8":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 8 hasted")
                        continue
                    case "9":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 1 hasted")
                        continue
                    case "10":
                        menu_asansor_tabaghat-=tabagh
                        tabagh+=menu_asansor_tabaghat
                        print("shoma dar tabagh 10 hasted")
                        continue
                    case _:
                        print("dorost bezan")
                        continue
            case "2":
                print(f"shoma dar tabagh {tabagh} hasted")
            case "3":
                tabagh-=tabagh
                print(f"shoma dar tabagh {tabagh} hasted")
            case "4":
                break
            case _:
                print("dorost bezan ")
                continue
    break