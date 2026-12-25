




import random
boje=1000000
tedad_sarbaz=0
tedad_manjenegh=0


while True:
    print("welcome")
    while True:
        menu_bazy=input("1.hamle          2.atak_khordan          3.sakhat        4.exit :")
        match menu_bazy:
            case "1":
                menu_bazy_hamle=input("1.hamle ba mangenegh         2.hamley adi         3.exit :")
                match menu_bazy_hamle :
                    case "1":
                        hamle_ba_mangenegh=int(input("ba chan ta manjenegh mekhay hamle kone :"))
                        if hamle_ba_mangenegh>tedad_manjenegh:
                            print("in tedad mangenegh nadared ")
                            continue
                        else:
                            print("hamle ba moyafaghayeyat anjam shod ")
                            continue
                    case "2":
                        hamle_ba_sarbaz=int(input("ba chan ta sarbaz mekhay hamle kone :"))
                        if hamle_ba_sarbaz>tedad_sarbaz:
                            print("in tedad sarbaz nadared ")
                            continue
                        else:
                            print("hamle ba mavafaghevat anjam shod ")
                            continue
                    case "3":
                        break
                    case _:
                        print("dorost bezan")
                        continue
            
            case "2":
                lest_=["shoma ba 20 sarbaz atak khorded", "2.shoma ba 10 manjenghegh atak khorded", "3.shoma ba 10 sarbaz atak khorded"]
                hamle=random.choice(lest_)
                atak=["ghal shma aseb khord","10 sarbaz shoma koshte shod"]
                aseb=random.choice(atak)
                print(hamle)
                if hamle==tedad_manjenegh or tedad_sarbaz:
                    print("hamle defaa shod")
                    continue
                else:
                    print(aseb)  
            case "3":
                menu_sakhat=input("1.sakhat sarbaz 200       2.sakhat_manjenegh 1200        3.exit :")
                match menu_sakhat:
                    case "1":
                        sakhat_sarbaz=int(input("chan ta sarbaz mekhay besaze :"))
                        gheymat=sakhat_sarbaz*200
                        if gheymat<=boje:
                            sakhat_sarbaz=+tedad_sarbaz
                            print("sakhete shode")
                            continue
                        else:
                            print("boje kafe nest")
                            continue
                    case "2":
                        sakhat_manjenegh=int(input("chan ta manjenegh mekhay besaze :"))
                        gheymat_=sakhat_manjenegh*1200
                        if gheymat_<=boje:
                            sakhat_manjenegh=+tedad_manjenegh
                            print("sakhete shode")
                            continue
                        else:
                            print("boje kafe nest")
                            continue
                    case "3":
                        break
                    case _:
                        print("dorost bezan")
                        continue
            case "4":
                break
            case _:
                print("dorost bezan")
                continue
                        



                        
                        

                        
                        
                        