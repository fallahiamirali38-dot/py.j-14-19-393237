





khared_mahsol=""
kif_pool=500
tedad_toop_mojode=20
tedad_f1maket_mojode=10
mablagh_kol_khared_shoma=0
    
while True:
    print("welcome")
    while True:
        menu_maghaze=input("1.namayesh_mahsol    2.namayesh_sabad_khared      3.mojodi      4. exit :")
        match menu_maghaze:
            case"4":
                break
            case "1":
                menu_maghaze_namayesh_mahsol=input("1.toop20    2. f1maket40    3.exit :")
                match menu_maghaze_namayesh_mahsol:
                    case"1":
                        tedad_toop=int(input("chan ta meghay:"))          
                        geymat_toop=tedad_toop*20
                        if tedad_toop>tedad_toop_mojode:
                            print("nadarem")
                            continue
                        else:

                            if geymat_toop>kif_pool:
                                print("pool nadarad")
                                continue
                            else:
                                print("dare sabad shoma ghrar gerefet")
                                khared_mahsol+="toop"
                                mablagh_kol_khared_shoma+=geymat_toop
                                kif_pool-=geymat_toop
                                print(f"mojode hesab shoma brabar ba:{kif_pool}")
                    
                                print(f"mahsolat entekhabe shoma brabar ba:{khared_mahsol}")
                    case"2":
                        tedad_f1maket=int(input("chan ta meghay:"))          
                        geymat_f1maket=tedad_f1maket*40
                        if tedad_f1maket>tedad_f1maket_mojode:
                            print("nadarem")
                            continue
                        else:

                            if geymat_f1maket>kif_pool:
                                print("pool nadarad")
                                continue
                            else:
                                print("dare sabad shoma ghrar gerefet")
                                khared_mahsol+="f1maket"
                                mablagh_kol_khared_shoma+=geymat_f1maket
                                kif_pool-=geymat_f1maket
                                print(f"mojode hesab shoma brabar ba:{kif_pool}")
                                print(f"mahsolat entekhabe shoma brabar ba:{khared_mahsol}")
                    case"3":
                        break
            case"2":
                print(f"namayesh_sabad_khared shoma brabar ba:{khared_mahsol}")
                print(f"mojode_koleshoma brabar ba:{mablagh_kol_khared_shoma}")

            case"3":
                print(f"mojodi_kolshomashoma brabar ba:{mablagh_kol_khared_shoma}")
                print(f"kif_pool shoma brabar ba:{kif_pool}")
            
        
            case _:
                print("dorost bezan")
                continue
            
            
    