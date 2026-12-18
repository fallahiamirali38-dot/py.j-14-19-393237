



kif_pool=50
mojodey_mahsol=0
total_toled_shode=0
total_forokhete_shode=0
total_tedad_toled_shode=0
total_tedad_forokhet_shode=0
while True:
    print("welcome")
    while True:
        menu_kar_khone=input("1.toled         2.forosh         3.barse mojode anbar        4.mohasebey daramad          5.mohasebe hazeney toled          6.gozaresh rozane         7.exit :")
        match menu_kar_khone:
            case "1":
                tedad_toled=int(input("chanta mekhaye toled kony :" ))
                geymat=tedad_toled*50
                if geymat>kif_pool:
                    print("mojode nadarad")
                else:
                    print(f"tedad {tedad_toled} ta mahsol toled shod")
                    kif_pool-=geymat
                    mojodey_mahsol+=tedad_toled
                    total_toled_shode+=geymat
                    total_tedad_toled_shode+=tedad_toled
                    continue
            case "2":
                tedad_forsh=int(input("chanta mekhaye be foroshe :" ))
                geymat_forosh=tedad_forsh*80
                if tedad_forsh>mojodey_mahsol:
                    print(f"{tedad_forsh} ta mahsol nadarem\n{mojodey_mahsol}ta mahsol darem")
                else:
                    print(f"tedad {tedad_forsh} ta mahsol forokhete shod")
                    kif_pool+=tedad_forsh
                    mojodey_mahsol-=tedad_forsh
                    total_forokhete_shode+=geymat_forosh
                    total_tedad_forokhet_shode+=tedad_forsh
                    continue
            case "3":
                mojodey=int(input("chan ta mahsol dar anbar dared :"))
                if mojodey==mojodey_mahsol:
                    print(f"dagheghan\n{mojodey_mahsol}dared")
                else:
                    print(f"eshtbah\nshoma {mojodey_mahsol} ta mahsol dared")
            case "4":
                dar_amad=total_tedad_forokhet_shode
                print(f"shoma {dar_amad} meghdar dar amad dared")
            case "5":
                print(f"dar majmoa {total_toled_shode} hazine dashte ast")
            case "6":
                print(f"tedada toled shod barabar ast ba {total_tedad_toled_shode}\ntedad forokht shod barabar ast ba {total_tedad_forokhet_shode}\ndar amad shoma barabar ast ba{dar_amad}\ntedada mahsolat baghe mande barabar ast ba {mojodey_mahsol}")
            case "7":
                break
            case _:
                print("dorost bezan")
                continue
    break
                
                 
                                

