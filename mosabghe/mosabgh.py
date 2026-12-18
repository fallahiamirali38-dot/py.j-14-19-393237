



emtyaz=0
rotbe=""
while True:
    print("welcome")
    while True:
        menu_mosabegh=input("1.shoro     2.emtyaz     3.rotbe       4.exit :")
        match menu_mosabegh:
            case"4":
                break
            case"1":
                menu_mosabegh_shoro=input("1.tarekhi        2.joghrafeyaye        3.exit :")
                match menu_mosabegh_shoro:
                    case"1":
                         menu_mosabegh_shoro_tarekhi=input("1.soal 1       2.soal 2      3.soal 3     4.soal  4      5.soal 5      6.exit :")
                         match menu_mosabegh_shoro_tarekhi:
                              case"1":
                                soal_1=input("moases dore sasany kodam ast\n(1.korosh      2.khashayar       3.ardesheraval       4.darvosh)")
                                match soal_1:
                                    case"1":
                                        print("javab dorost ast")
                                        emtyaz+=10
                                        rotbe+="dorost-"
                                        continue
                                    case"2":
                                        print("javab eshtebah ast\n javab dorost korosh")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case"3":
                                        print("javab eshtebah ast\n javab dorost korosh")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case"4":
                                        print("javab eshtebah ast\n javab dorost korosh")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                              case"2":
                                 soal_2=input("dar kodam az en doran iran be doranhonar marof bod\n(1.ashkanyan       2.sasanyan      3.hakhamnshyan       4.safaye)")
                                 match soal_2:
                                     case"1":
                                         print("javab eshtebah ast\n javab dorost hakhamnshyan")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"2":
                                          print("javab eshtebah ast\n javab dorost hakhamnshyan")
                                          emtyaz-=10
                                          rotbe+="eshtebah-"
                                          continue
                                     case"3":
                                          print("javab dorost ast")
                                          emtyaz+=10
                                          rotbe+="dorost-"
                                          continue
                                     case"4":
                                          print("javab eshtebah ast\n javab dorost hakhamnshyan")
                                          emtyaz-=10
                                          rotbe+="eshtebah-"
                                          continue
                              case"3":
                                 soal_3=input("kodam nabard baes soghot sasanyanva vorod eslam be iran bode ast\n(1.jang ba eskandar      2.jang ba rome   3.jang ghadeseye       4.jang ba moghol)")
                                 match soal_3:
                                     case"1":
                                         print("javab eshtebah ast\n javab dorost jang ghadeseye")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"2":
                                         print("javab eshtebah ast\n javab dorost jang ghadeseye")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"3":
                                         print("javab dorost ast")
                                         emtyaz+=10
                                         rotbe+="dorost-"
                                         continue 
                                     case"4":
                                         print("javab eshtebah ast\n javab dorost jang ghadeseye")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                              case"4":
                                 soal_4=input("paytakhte dore hakhamnsheyan kodam ast\n(1.sose      2.pasargad      3.takhte_jamshed      4.hamedan) ")
                                 match soal_4:
                                     case"1":
                                         print("javab eshtebah ast\n javab dorost jang takhte_jamshed")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"2":
                                         print("javab eshtebah ast\n javab dorost jang takhte_jamshed")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"3":
                                         print("javab dorost ast")
                                         emtyaz+=10
                                         rotbe+="dorost-"
                                         continue
                                     case"3":
                                         print("javab eshtebah ast\n javab dorost jang takhte_jamshed")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"4":
                                         print("javab eshtebah ast\n javab dorost jang takhte_jamshed")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                              case"5":
                                 soal_5=input("kodam shah ke ba fateh iran doran tlaye honare iran ra raghm zadand\n(1.nader_shah_afshar      2.shah_abas_aval     3.esmayel_safave      4.yaha_khar) ")
                                 match soal_5:
                                     case"1":
                                         print("javab eshtebah ast\n javab dorost shah_abas_aval")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"2":
                                         print("javab dorost ast")
                                         emtyaz+=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"3":
                                         print("javab eshtebah ast\n javab dorost shah_abas_aval")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                                     case"4":
                                         print("javab eshtebah ast\n javab dorost shah_abas_aval")
                                         emtyaz-=10
                                         rotbe+="eshtebah-"
                                         continue
                              case"6":
                                 break
                              case _:
                                print("dorost bezan")
                                continue
                    case"2":
                        menu_mosabegh_shoro_joghrafeyaye=input("1.soale 1       2.soale 2      3.soale 3     4.soale  4      5.soale 5      6.exit :")
                        match menu_mosabegh_shoro_joghrafeyaye: 
                            case"1":
                                soale_1=input("boland taren koh iran che nam darad\n(1.damavand     2.sabalan     3.alborz      4.kadk)")
                                match soale_1:
                                    case "1":
                                        print("javab dorost ast")
                                        emtyaz+=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "2":
                                        print("javab eshtebah ast\n javab dorost damavand")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "3":
                                        print("javab eshtebah ast\n javab dorost damavand")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "4":
                                        print("javab eshtebah ast\n javab dorost damavand")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                            case "2":
                                soale_2=input("bozorg taren daryach iran kodam ast\n(1.oromeye     2.ark      3.shor      4.hamon)")
                                match soale_2:
                                    case "1":
                                        print("javab dorost ast")
                                        emtyaz+=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "2":
                                        print("javab eshtebah ast\n javab dorost oromeye")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "3":
                                        print("javab eshtebah ast\n javab dorost oromeye")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "4":
                                        print("javab eshtebah ast\n javab dorost oromeye")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                            case "3":
                                soale_3=input("kodam rod khan dar iran jaryan darad\n(1.nel      2.amazon     3.karon     4.danob)")
                                match soale_3:
                                    case "1":
                                        print("javab eshtebah ast\n javab dorost karon")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "2":
                                        print("javab dorost ast")
                                        emtyaz+=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "3":
                                        print("javab eshtebah ast\n javab dorost karon")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "4":
                                        print("javab eshtebah ast\n javab dorost karon")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                            case "4":
                                soale_4=input("kodam kesh var ham marz iran ast \n(1.aragh      2.torkamanestan        3.pakestan      4.afghanstan)")
                                match soale_4:
                                    case "1":
                                        print("javab eshtebah ast\n javab dorost torkamenstan")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "2":
                                        print("javab dorost ast")
                                        emtyaz+=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "3":
                                        print("javab eshtebah ast\n javab dorost torkamenstan")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "4":
                                        print("javab eshtebah ast\n javab dorost torkamenstan")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                            case "5":
                                soale_5=input("kodam darya dar shomal iran gharar darad\n(1.dayay sorkh      2.daryay khazar      3.daryay oman     4.daryay medetarane)")
                                match soale_5:
                                    case "1":
                                        print("javab eshtebah ast\n javab dorost daryay khazar")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "2":
                                        print("javab dorost ast")
                                        emtyaz+=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "3":
                                        print("javab eshtebah ast\n javab dorost daryay khazar")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                                    case "4":
                                        print("javab eshtebah ast\n javab dorost daryay khazar")
                                        emtyaz-=10
                                        rotbe+="eshtebah-"
                                        continue
                            case "6":
                                break
                            case _:
                                print("dorost bezan")
                                continue
                    case "3":
                        break
            case "2":
                print(f"emteyaz shoma barabar ba {emtyaz}")
            case "3":
                print(f"rotbe shoma brabar ast ba {rotbe}")
            case _:
                print("dorost bezan")                    
    break



                                


                                

                                        

                                        
                                        



                                        

                                                  
                                        

                   