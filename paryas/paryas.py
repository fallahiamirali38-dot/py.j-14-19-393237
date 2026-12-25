


tedad_belet_adi_khared_shode=0
tedad_belet_vip_khared_shode=0
mojode_belet_paryaz_adi=50
mojode_belet_paryaz_vip=50
toman=0
while True:
    print("welcome")
    while True:
        menu_paryaz=input("1.khared_belet_adi          2.khared_belet_vip       3.faktor         4.exit :")
        match menu_paryaz:
            case "1":
                tedad_belet_adi=int(input("chan to belet mekhayan :"))
                gheymat_belet_adi=tedad_belet_adi*1200
                tedad_belet_adi_khared_shode=tedad_belet_adi
                toman+=gheymat_belet_adi

                if tedad_belet_adi_khared_shode>50:
                    print(f"in tedad bit nadaren faghat {mojode_belet_paryaz_adi} darem")
                    
                    continue
                else:
                    print("khared shoma ba moyafagheyat anjam shod")
                    continue
            case "2":
                tedad_belet_vip=int(input("chan to belet mekhayan :"))
                gheymat_belet_vip=tedad_belet_vip*2000
                tedad_belet_vip_khared_shode=tedad_belet_vip
                toman+=gheymat_belet_vip

                if tedad_belet_vip_khared_shode>50:
                    print(f"in tedad bit nadaren faghat {mojode_belet_paryaz_vip} darem")
                    
                    continue
                else:
                    print("khared shoma ba moyafagheyat anjam shod")
                    continue
            
            case "3":
               print(f"shoma bayad mablagh{toman} ra pardakhat koned")

            case "4":
                break
            case _:
                print("dorost bezan")
                continue
    break
                

                