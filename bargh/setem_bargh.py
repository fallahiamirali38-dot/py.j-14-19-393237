



toman=0
varez_masraf=""

while True:
    print("welcome")
    while True:
        menuu_sestem_bargh=input("1.sabet_masraf_bargh     2.hzine      3.varezi_hazin     4.exit:")
        match menuu_sestem_bargh:
            case "1":
                menuu_sabet_masraf_bargh=int(input("meghdar masraf mah akher ra benevesed :"))
                if menuu_sabet_masraf_bargh<100:
                    print("shoma bayad mablag 500 toman pardakhat koned")
                    toman+=500
                    continue
                elif 100<=menuu_sabet_masraf_bargh<300:
                    print("shoma bayad mablag 1000 toman pardakhat koned")
                    toman+=500
                    continue
                else:
                    print("shoma bayad mablag 1500 toman pardakhat koned")
                    toman+=1500
                    continue
            case "2":
                print(f"shoma bayad mablag toman {toman} pardakhat koned")
                continue
            case "3":
                if menuu_sabet_masraf_bargh <100:
                    print("shoma barg kame masraf karded")
                    varez_masraf+="kam masraf"
                    continue
                elif 100<=menuu_sabet_masraf_bargh<300:
                    print("shoma barg por masraf karded")
                    varez_masraf+="por masraf"
                    continue
            case "4":
                break
            case _:
                print("dorost bezan")
                continue
                
                
