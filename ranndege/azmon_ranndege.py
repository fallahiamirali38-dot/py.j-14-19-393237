



emtyaz=0
rotbe=""
while True:
    print("welcome")
    while True:
        menu_mosabegh=input("1.shoro     2.nateje       3.exit :")
        match menu_mosabegh:
            case"3":
                break
            case"1":
                menu_azmon_ranandege_shoro=input("1.soal 1       2.soal 2      3.soal 3     4.soal  4      5.soal 5     6.soal 6         7.soal 7            8.soal 8             9.soal 9               10.soal 10 :")
                match menu_azmon_ranandege_shoro:
        
                    case"1":
                      soal_1=input("manay cheragh ghermez khest \n(1.tavaghof     2.sorat       3.harekat       4.charfesh)")
                      match soal_1:
                            case"1":
                              print("javab dorost ast")
                              emtyaz+=2
                              rotbe+="dorost-"
                              continue
                            case"2":
                              print("javab eshtebah ast\n javab dorost tavaghof")
                              emtyaz-=2
                              rotbe+="eshtebah-"
                              continue
                            case"3":
                              print("javab eshtebah ast\n javab dorost tavaghof")
                              emtyaz-=2
                              rotbe+="eshtebah-"
                              continue
                            case"4":
                              print("javab eshtebah ast\n javab dorost tavaghof")
                              emtyaz-=2
                              rotbe+="eshtebah-"
                              continue
                    case"2":
                        soal_2=input("ghabal az pechedan bayad chekar kard \n(1.bogh       2.tormaz      3.rahnama       4.panjere)")
                        match soal_2:
                            case"1":
                               print("javab eshtebah ast\n javab dorost rahnama")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                            case"2":
                                print("javab eshtebah ast\n javab dorost rahnama")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case"3":
                                print("javab dorost ast")
                                emtyaz+=2
                                rotbe+="dorost-"
                                continue
                            case"4":
                                print("javab eshtebah ast\n javab dorost rahnama")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                    case"3":
                        soal_3=input("dar jadey barek aval ke bayad rad shayad \n(1.hame     2.mashen sarea  3.mashen kochak       4.mashen bozorg)")
                        match soal_3:
                            case"1":
                               print("javab eshtebah ast\n javab dorost mashen kochak")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                            case"2":
                               print("javab eshtebah ast\n javab dorost mashen kochak")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                            case"3":
                               print("javab dorost ast")
                               emtyaz+=2
                               rotbe+="dorost-"
                               continue 
                            case"4":
                               print("javab eshtebah ast\n javab dorost mashen kochak")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                    case"4":
                        soal_4=input("faseley emen ba mashen jolo cheghadr ast \n(1.sefer     2.kame      3.monaseb      4.zeyad) ")
                        match soal_4:
                            case"1":
                               print("javab eshtebah ast\n javab dorost monaseb")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                            case"2":
                               print("javab eshtebah ast\n javab dorost monaseb")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                            case"3":
                               print("javab dorost ast")
                               emtyaz+=2
                               rotbe+="dorost-"
                               continue
                            
                            case"4":
                               print("javab eshtebah ast\n javab dorost monaseb")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                    case"5":
                        soal_5=input("dar havay barone bayad ba che sorate raft \n(1.zeyad      2.kam     3.bedon tagher      4.sabet) ")
                        match soal_5:
                            case"1":
                               print("javab eshtebah ast\n javab dorost kam ")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                            case"2":
                               print("javab dorost ast")
                               emtyaz+=2
                               rotbe+="eshtebah-"
                               continue
                            case"3":
                               print("javab eshtebah ast\n javab dorost kam ")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                            case"4":
                               print("javab eshtebah ast\n javab dorost kam ")
                               emtyaz-=2
                               rotbe+="eshtebah-"
                               continue
                    case "6":
                        soal_6=input("\n(1.khat mamnoa     2.sebghat azad     3.park kardan      4.zayad kardan soeat)")
                        match soal_6:
                            case "1":
                                 print("javab dorost ast")
                                 emtyaz+=2
                                 rotbe+="eshtebah-"
                                 continue
                            case "2":
                                 print("javab eshtebah ast\n javab dorost khat mamnoa")
                                 emtyaz-=2
                                 rotbe+="eshtebah-"
                                 continue
                            case "3":
                                 print("javab eshtebah ast\n javab dorost khat mamnoa")
                                 emtyaz-=2
                                 rotbe+="eshtebah-"
                                 continue
                            case "4":
                                 print("javab eshtebah ast\n javab dorost khat mamnoa")
                                 emtyaz-=2
                                 rotbe+="eshtebah-"
                    case "7":
                        soal_7=input("ghabl az obor az khat aber peyad bayad che kard\n(1.kam kardan sorat     2.zeyad kardan sorat      3.bogh      4.naded gereftan)")
                        match soal_7:
                            case "1":
                                print("javab dorost ast")
                                emtyaz+=2
                                rotbe+="eshtebah-"
                                continue
                            case "2":
                                print("javab eshtebah ast\n javab dorost kam kardan sorat")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "3":
                                print("javab eshtebah ast\n javab dorost kam kardan sorat")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "4":
                                print("javab eshtebah ast\n javab dorost kam kardan sorat")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                    case "8":
                        soal_8=input("dar park kardan tormoz daste bayad che shayad \n(1.raha      2.ghat shavad     3.keshede shavad     4.mohem nest)")
                        match soal_8:
                            case "1":
                                print("javab eshtebah ast\n javab dorost keshede shavad")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "2":
                                print("javab dorost ast")
                                emtyaz+=2
                                rotbe+="eshtebah-"
                                continue
                            case "3":
                                print("javab eshtebah ast\n javab dorost keshede shavad")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "4":
                                print("javab eshtebah ast\n javab dorost keshede shavad")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                    case "9":
                        soal_9=input("yaghete chedagh zard shod bayad che kard \n(1.sorat      2.amade tavaghof shavem        3.mohem nest      4.boghe)")
                        match soal_9:
                            case "1":
                                print("javab eshtebah ast\n javab dorost amade tavaghof shavem")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "2":
                                print("javab dorost ast")
                                emtyaz+=2
                                rotbe+="eshtebah-"
                                continue
                            case "3":
                                print("javab eshtebah ast\n javab dorost amade tavaghof shavem")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "4":
                                print("javab eshtebah ast\n javab dorost amade tavaghof shavem")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                    case "10":
                        soal_10=input("estafade az kamar band emeny baray kest \n(1.faght ranande      2.hame      3.hech kas     4.faghat sar neshen ha)")
                        match soal_10:
                            case "1":
                                print("javab eshtebah ast\n javab hame")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "2":
                                print("javab dorost ast")
                                emtyaz+=2
                                rotbe+="eshtebah-"
                                continue
                            case "3":
                                print("javab eshtebah ast\n javab hame")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                            case "4":
                                print("javab eshtebah ast\n javab hame")
                                emtyaz-=2
                                rotbe+="eshtebah-"
                                continue
                    case _:
                        print("dorost bezan")
                        continue
            case "2":
                if emtyaz>=14:
                    print(f"shoma ghabol shoded ba nomrey{emtyaz} \nva ba rotbey{rotbe}")
                else:
                
                    print(f"shoma rad shoded ba nomrey{emtyaz} \nva ba rotbey {rotbe}")
            case _:
                print("dorost bezan")                    
    break