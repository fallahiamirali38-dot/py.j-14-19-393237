



tedad_belet_adi_khared_shode=0
tedad_belet_vip_khared_shode=0
toman=0
while True:
    print("welcome")
    while True:
        menu_cenama=input("1.khared_belet_adi          2.khared_belet_vip      3.takhfif       4.faktor         5.exit :")
        match menu_cenama:
            case "1":
                tedad_belet_adi=int(input("chan to belet mekhayan :"))
                gheymat_belet_adi=tedad_belet_adi*100
                tedad_belet_adi_khared_shode=tedad_belet_adi
                toman+=gheymat_belet_adi

                if tedad_belet_adi_khared_shode>=5:
                    print("khared shoma ba moyafagheyat anjam shod\nshoma 15% takhfef gerfted\nbaray moshahedy takhfif be bakhshe takhfifi berayed")
                    print(f"gheymat bdon takhfifi : {gheymat_belet_adi}")
                    continue
                else:
                    print("khared shoma ba moyafagheyat anjam shod")
                    continue
            case "2":
                tedad_belet_vip=int(input("chan to belet mekhayan :"))
                gheymat_belet_vip=tedad_belet_vip*200
                tedad_belet_vip_khared_shode=tedad_belet_vip
                toman+=gheymat_belet_vip

                if tedad_belet_vip_khared_shode>=5:
                    print("khared shoma ba moyafagheyat anjam shod\nshoma 15% takhfef gerfted\nbaray moshahedy takhfif be bakhshe takhfifi berayed")
                    print(f"gheymat bdon takhfifi : {gheymat_belet_vip}")
                    continue
                else:
                    print("khared shoma ba moyafagheyat anjam shod")
                    continue
            case "3":
                if tedad_belet_adi_khared_shode>=5 or tedad_belet_vip_khared_shode>=5:
                    takhfifi=toman(85/100)
                    print(f"shoma bayad {takhfifi} mablagh ra pardakhat koned")
            case "4":
                if tedad_belet_adi_khared_shode>=5 or tedad_belet_vip_khared_shode>=5:
                    print(f"shoma bayad {takhfifi} mablagh ra pardakhat koned")
                else:
                    print(f"shoma bayad {toman} mablagh ra pardakhat koned")

            case "5":
                break
            case _:
                print("dorost bezan")
                continue
    break
                

                