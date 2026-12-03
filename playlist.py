
from os import system
import msvcrt
import random


all_music =[{"name" : "baroon delam khast" , "artist" : "shadmehr aghili" , "album" : " " , "gener" : "ghamgin" , "priority" : 1 , "music_score" : 1 , "user_move" : 0} , {"name" : "sokoote ghalbeto beshkan o bargard" , "artist" : "mohsen yegane" , "album" : "sokoot" , "gener" : "ghamnak" , "priority" : 2 , "music_score" : 1 , "user_move" : 0} , {"name" : "shab" , "artist" : "shahram shab pare" , "album" : " " , "gener" : "shad" , "priority" : 3 , "music_score" : 1 , "user_move" : 0} , {"name" : "bi rahm" , "artist" : "shadmehr" , "album" : "bi rahm" , "gener" : "gham" , "priority" : 4 , "music_score" : 1 , "user_move" : 0} , {"name" : "chera rafti" , "artist" : "homayoon shajarian" , "album" : " " , "gener" : "dram" , "priority" : 5 , "music_score" : 1 , "user_move" : 0} , {"name" : "zaboone zargari" , "artist" : "shamaei zade" , "album" : " " , "gener" : "shad" , "priority" : 6 , "music_score" : 1 , "user_move" : 0} , {"name" : "male man bash" , "artist" : "moein z" , "album" : "male man bash" , "gener" : "oother" , "priority" : 7 , "music_score" : 1 , "user_move" : 0} , {"name" : "hamdam" , "artist" : "moein" , "album" : "shomal" , "gener" : "other" , "priority" : 8 , "music_score" : 1 , "user_move" : 0} ]


artists = []
singer_list = []
artistss = []


geners = []
geners_list = []

generss = []

albums = []

play_lists = []

r = "REZA"
e = "REZA"
z = "REZA"
a = "REZA"
o = "    "


s1 = [o,o,o,r,r,r,r,r,o,o,e,e,e,e,e,o,z,z,z,z,z,z,o,o,o,o,a,a,o,o,o,o,o,o]
s2 = [o,o,o,r,o,o,o,r,r,o,e,e,e,e,e,o,z,z,z,z,z,z,o,o,o,a,a,a,a,o,o,o,o,o]
s3 = [o,o,o,r,o,o,o,r,r,o,e,o,o,o,o,o,o,o,o,o,z,z,o,o,a,a,o,o,a,a,o,o,o,o]
s4 = [o,o,o,r,o,r,r,r,o,o,e,o,o,o,o,o,o,o,o,z,z,o,o,a,a,o,o,o,o,a,a,o,o,o]
s5 = [o,o,o,r,r,r,o,o,o,o,e,e,e,e,e,o,o,o,z,z,o,o,o,a,a,a,a,a,a,a,a,o,o,o]
s6 = [o,o,o,r,o,r,o,o,o,o,e,o,o,o,o,o,o,z,z,o,o,o,o,a,a,a,a,a,a,a,a,o,o,o]
s7 = [o,o,o,r,o,r,r,o,o,o,e,o,o,o,o,o,z,z,o,o,o,o,o,a,a,o,o,o,o,a,a,o,o,o]
s8 = [o,o,o,r,o,o,r,r,o,o,e,e,e,e,e,o,z,z,z,z,z,z,o,a,a,o,o,o,o,a,a,o,o,o]
s9 = [o,o,o,r,o,o,o,r,r,o,e,e,e,e,e,o,z,z,z,z,z,z,o,a,a,o,o,o,o,a,a,o,o,o]

reza = [s1 , s2 , s3 , s4 , s5 , s6 , s7 , s8 , s9]

lenth_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 ]


def play(select_music , play_list) :
    is_paused = False
    shuffle = False
    repeat = False
    speed = 30000000
    speed_s = 10
    theme = 1
    while True:
        if msvcrt.kbhit():
            key = msvcrt.getch().decode('utf-8', errors='ignore').lower()
            
            if key == 'p':
                is_paused = not is_paused
            elif key == 'n':     
                if shuffle == False :
                    old = select_music
                    if y < len(play_list)-1 :
                        select_music = play_list[y+1]
                        y +=1
                    elif y == len(play_list)-1 :
                        if repeat == False :
                            break
                        else :
                            select_music = play_list[0]
                            y = 0

                else :
                    while True :
                        chois_track = random.choice(play_list)
                        if chois_track == select_music :
                            continue
                        else :
                            old = select_music
                            select_music = chois_track
                            break
            
            elif key == 'y' :
                select_music = play_list[y-1]
            elif key == 's' :
                shuffle = not shuffle
            elif key == 'r' :
                repeat = not repeat
            elif key == 'd' :
                if 5<speed_s<21 :
                    speed = speed + 1000000
                    speed_s -= 1
                else :
                    speed = speed
                    speed_s = speed_s
                
            elif key == 'u' :
                if 4<speed_s<20 :
                    speed = speed - 1000000
                    speed_s += 1
                else :
                    speed = speed
                    speed_s = speed_s
            elif  key == 't' :
                theme +=1
                if theme > 3 :
                    theme = 1
                
            elif key == 'q':       
                break

        system("cls")
        if shuffle == False :
            shuffle_status = 'off'
        else :
            shuffle_status = 'on'

        if repeat == False :
            repeat_status = 'off'
        else :
            repeat_status = 'on'

        print(f"     shuffle(S) : {shuffle_status}                                               repeat(R) : {repeat_status}                                     speed screen(D , U) : {speed_s}")
        print(f"     album : {select_music['album']}                    {select_music['name']}                      {select_music['artist']}                       {select_music['gener']}")
        if is_paused == False :
            play_status = "[PLAYING]" 
        else :
            play_status = "[PAUSED]"
        
        print(f"     Status: {play_status}                      (T)heme : {theme} \n         <<(Y)previous                 (P)pause/Play || |>                   (N)next >>                  (Q)uit")
        
        if theme == 1 :
            print("-" * 200)
            if  is_paused == False:
                
                for i in reza :
                    x = len(i)
                    end = i[x-1]
                    for j in range(x , 0 , -1) :
                        
                        i[j-1] = i[j-2]
                    i[0] = end

            for i in reza :
                for j in i :
                    print(j , end=" ")
                print()

            print("-" * 200)
        elif theme == 2 :
            print("-" * 150)
            if  is_paused == False:
                chois = random.sample(lenth_list, 30)
    
            for i in range(15):
                print("          ", end="")
                for j in chois:
                    if j >= (15 - i):
                        print("===", end=" ")
                    else:
                        print("   ", end=" ")
                print()
            print("-" * 150)
        
        for p in range(speed) :
            continue
    return()






for i in all_music :
    if i['artist'] in artists :
                
        for q in singer_list :
            if q['name_singer'] == i['artist'] :

                q['tedad'] += 1
    else :
        tedad = 1
        singeer = {"name_singer" : i['artist'] , "tedad" : tedad}
        singer_list.append(singeer)
        artists.append(i['artist'])

    if i['gener'] in geners :
    
        for q in geners_list :
            if q['music_gener'] == i['gener'] :

                q['tedadd'] += 1
    else :
        tedadd = 1
        geneer = {"music_gener" : i['gener'] , "tedadd" : tedadd}
        geners_list.append(geneer)
        geners.append(i['gener'])




while True :
    system("cls")
    menu = input("1.all songs \n2.playlists \n3.artists \n4.geners \n5.exit \n")
    match menu :
        case "1" :
            system("cls")
            while True :
                menu = input("1.veiw \n2.add music \n3.edit \n4.exit \n")
                match menu :
                    case "1" :
                        if len(all_music) < 1:
                            print("no song")
                            continue
                        else :
                            system("cls")
                            music_list_2 = []
                            music_list_3 = []
                            music_list_4 = []

                            for a in all_music :
                                if a['user_move'] == 0 :
                                    music_list_2.append(a)
                                elif a['user_move'] == 1 :
                                    music_list_3.append(a)

                            if len(music_list_2) > 0 :
                                for o in music_list_2 :
                                    singer = o['artist']
                                    genre_music = o['gener']
                                    for r in singer_list :
                                        if r['name_singer'] == singer :

                                            tedad_ahang =  r['tedad']
                                    
                                    tedad_kole_singer = len(singer_list)                
                                    tedade_kole_sings = len(music_list_2)                
                                    score_music_singer = tedad_ahang*(tedad_kole_singer/tedade_kole_sings)                
                                    tedad_kole_gener = len(geners_list)
                                    
                                    for r in geners_list :
                                        if r['music_gener'] == genre_music :

                                            tedad_gener =  r['tedadd']  

                                    score_music_gener = tedad_gener*(tedad_kole_gener/tedade_kole_sings)                
                                    music_score = score_music_gener*score_music_singer*100                
                                    o['music_score'] = music_score
                                    music_list_2.sort(key=lambda x: x['music_score'] , reverse=True)
                                music_list_3.sort(key=lambda x: x['priority'])
                                    
                                c = 1
                                for e in music_list_2 :
                                    
                                    e['priority'] = c
                                    
                                    c +=1
                                music_list_2.sort(key=lambda x: x['priority'])

                                k = 1
                                kh = 0
                                for b in range (len(all_music)) :
                                    kh = 0
                                    for c in music_list_3 :
                                        if c['priority'] == k :
                                            music_list_4.append(c)
                                            music_list_3.remove(c)
                                            kh = 1
                                        else :
                                            break
                                    if kh == 1 :
                                        continue
                                    vas = music_list_2[0]
                                    vas['priority'] = k
                                    music_list_4.append(vas)
                                    music_list_2.remove(vas)
                                    k+=1
                                p = 1
                                for g in music_list_4 :
                                    g['priority'] = p
                                    p += 1
                            if len(music_list_3) > 0 :
                                all_music = music_list_4
                            else :
                                all_music = music_list_4
    
                            all_music.sort(key=lambda x: x['priority'])
                            
                            print(f"(S)earch                (Q)uit")
                            for s in all_music :
                                print(f"{s['priority']} : {s['name']} {s['artist']} | album : {s['album']} gener : {s['gener']}")
                                   
                            select = input().lower().strip()
                            if select == "q" :
                                break
                            elif select == "s" :
                            
                                search_list = []
                                search_key = input("search : ")
                                for s in all_music :
                                    if search_key in s['name'] or search_key in s['artist'] or search_key in s['album'] or search_key in s['gener'] :
                                        search_list.append(s)
                                if len(search_list) == 0 :
                                    print("not found")
                                    break
                                k = 1
                                system("cls")
                                print("(Q)uit")
                                for s in search_list :
                                    
                                    print(f"{k} : {s['name']} {s['artist']} | album : {s['album']} gener : {s['gener']}")
                                    k += 1
                                
                                select = input().lower().strip()
                                if select == "q" :
                                    break
                                else :
                                    if select.isdigit() :
                                        select = int(select)
                                    else :
                                        continue

                                if select <= 0 or select > k :
                                    print("out of range")
                                else :
                                    select_music = search_list[select-1]
                            else :
                                if select.isdigit() == True :
                                    select = int(select)
                                    if 0 < select <= len(all_music) :
                                        select_music = all_music[select-1]
                                    else :
                                        print("out of range")
                                else :
                                    print("out of range")

                            select = select_music['priority']
                            y = select-1

                            
                            
                            s_music = all_music[y]
                            play(select_music=s_music , play_list=all_music)
            
                    case "2" :
                        system("cls")
                        name = input("enter name of music :\n")
                        artist = input("enter singer of music :\n")
                        album = input("enter album of music :\n")
                        gener = input("enter genre of music :\n")
                        music_score = 1
                        user_move = 0
                        priority = len(all_music)+1
                        
            
                        if artist in artists :
            
                            for q in singer_list :
                                if q['name_singer'] == artist :
            
                                    q['tedad'] += 1
                        else :
                            tedad = 1
                            singeer = {"name_singer" : artist , "tedad" : tedad}
                            singer_list.append(singeer)
                            artists.append(artist)
            
                        if gener in geners :
                        
                            for q in geners_list :
                                if q['music_gener'] == gener :
            
                                    q['tedadd'] += 1
                        else :
                            tedadd = 1
                            geneer = {"music_gener" : gener , "tedadd" : tedadd}
                            geners_list.append(geneer)
                            geners.append(gener)
            
                        all_music.append(music)
                        print("Song added successfully.") 

                        music = {"priority" : priority , "name" : name , "artist" : artist , "album" : album , "gener" : gener , "music_score" : music_score , "user_move" : user_move }

                        all_music.append(music)

                    case "3" :
                        system("cls")
                        for s in all_music :
                            print(f"{s['priority']}. {s['artist']} - {s['name']} | Genre: {s['gener']} | Album: {s['album']}")
                        num = int(input("please enter number of music :\n"))
                        if 0 < num <= len(all_music) :
                            s = all_music[num-1]
                            print(f"{s['priority']}. {s['artist']} - {s['name']} | Genre: {s['gener']} | Album: {s['album']}")
                            while True :
                                menu = input("1.edit prioperty \n2.delete music \n3.exit \n")
                                match menu :
                                    case "1" :
                                        system("cls")
                                        new_prioperty = int(input("please enter new perioperty :\n"))                            
                                        for i in all_music :
                                            j = i['priority']
                                            if j == new_prioperty :
                                                start = all_music.index(i)
                                                end = all_music.index(s)
                                                for p in range (start , end) :
                                                    l = all_music[p]
                                                    bp = l['priority']
                                                    l['priority'] = bp + 1
                                        s['priority'] = new_prioperty
                                        s['user_move'] = 1
                                        all_music.sort(key=lambda x: x['priority'])
                                        break
            
                                    case "2" :
                                        system("cls")
                                        x = 0
                                        for i in all_music :
                                            if x == 1 :
                                                break
                                            j = i['priority']
                                            if j == s['priority']+1 :
                                                start = all_music.index(i)
                                                end = len(all_music)
                                                for p in range (start , end) :
                                                    l = all_music[p]
                                                    print(l)
                                                    bp = l['priority']
                                                    l['priority'] = bp - 1
                                                x = 1
                                        
                                        m_sing = s['artist']
            
                                        for d in singer_list :
                                            if d['name_singer'] == m_sing :
                                                d['tedad'] -= 1
            
                                        singer_list.sort(key=lambda x: x['tedad'])
            
                                        m_gener = s['gener']
                                                                    
                                        for d in geners_list :
                                            if d['gener'] == m_gener :
                                                d['tedadd'] -= 1
            
                                        geners_list.sort(key=lambda x: x['tedadd'])                       
                                        
                                        removed = all_music.pop(num-1)
                                        print(f"Song '{removed['name']}' removed.")
                                        
                                        all_music.sort(key=lambda x: x['priority'])
                                        break
                                    case "3" :
                                        break
                                    case _ :
                                        continue
                    case "4" :
                        break
                    case _ :
                        continue
        case "2" :
            while True :
                system("cls")
                print(" (A)dd          (E)dit        (Q)uit")
                if len(play_lists) == 0 :
                    print("no playlist")
                else :
                    l = 1
                    for s in play_lists :
                        print(l , 'name')
                        l += 1
                select = input().strip().lower()
                if select == "a" :
                    system("cls")
                    playlist_name = input("please enter playlist name :\n")
                    add_list = []
                    while True :
                        menu = input("1.add music \n2.exit \n")
                        match menu :
                            case "1" :
                                for s in all_music :
                                    print(f"{s['priority']}. {s['artist']} - {s['name']} | Genre: {s['gener']} | Album: {s['album']} ")
                                num = int(input("please enter the number of music for add to playlist :\n"))
                                add = all_music[num-1]
                                
                                add_list.append(add)
                                for sh in add_list :
                                    print(f"{sh['priority']}. {sh['artist']} - {sh['name']} | Genre: {sh['gener']} | Album: {sh['album']} ")
                                
                            case "2" :
                                playlist = {"name" : playlist_name , "musics" : add_list}
                                play_lists.append(playlist)
                                break
                            case _ :
                                continue
                if select == "e" :
                    system("cls")
                    while True :
                        print("(Q)uit")
                        l = 1
                        for s in play_lists :
                            print(l , 'name')
                            l += 1
                        num = input().strip().lower()
                        if num == "q" :
                            break
                        elif num.isdigit() :
                            num = int(num)
                            
                        else :
                            continue

                        menu = input("1.edit musics \n2.delete playlist \n3.exit")
                        match menu :
                            case "1" :
                                while True :
                                    
                                    selects = play_lists[num-1]
                                    l = 1
                                    listt = selects['musics']
                                    for s in listt :
                                        print(l , s)
                                        l += 1
                                    num = input().strip().lower()
                                    if num.isdigit() :
                                        num = int(num)
                                    else :
                                        continue

                                    listt.remove(listt[num-1])
                                    
                            case "2" :
                                play_lists.remove(play_lists[num-1])
                            case "3" :
                                break
                            case _:
                                continue
                if select == "q" :
                    break
                if select.isdigit() :
                    select = int(select)
                    play_list = play_lists[select-1]
                    for sh in play_list['musics'] :
                        print(f"{sh['priority']}. {sh['artist']} - {sh['name']} | Genre: {sh['gener']} | Album: {sh['album']} ")
                    num = input()
                    if num.isdigit() :
                        num = int(num)
                    else :continue
                    listt = play_list['musics']
                    s_music = listt[num-1]
                    play(select_music=s_music , play_list=listt)
                    

        case "3" :
            while True :
                system("cls")
                listt = []
                print("(S)earch            Q(uit)")
                l = 1
                for s in singer_list :
                    print (l , s['name_singer'])
                    l += 1
                num = input().strip().lower()
                if num == "q" :
                    break
                elif num == "s" :
                    search_list = []
                    search_key = input("search : ")
                    for s in singer_list :
                        if search_key in s['name_singer'] :
                            search_list.append(s)
                    if len(search_list) == 0 :
                        print("not found")
                        break
                    k = 1
                    system("cls")
                    print("(Q)uit")
                    for s in search_list :
                        
                        print(f"{k} : {s['name_singer']} ")
                        k += 1
                    
                    select = input().lower().strip()
                    if select == "q" :
                        break
                    else :
                        if select.isdigit() :
                            select = int(select)
                        else :
                            continue

                    if select <= 0 or select > k :
                        print("out of range")
                    else :
                        select_artist = search_list[select-1]
                if num.isdigit() :
                    num = int(num)
                    select_artist = singer_list[num-1]
                system("cls")
                print(f" artist : {select_artist['name_singer']} number of musics : {select_artist['tedad']}")
                l = 1
                for sh in all_music :
                    if select_artist['name_singer'] == sh['artist'] :
                        print(f"{l}. {sh['artist']} - {sh['name']} | Genre: {sh['gener']} | Album: {sh['album']} ")
                        listt.append(sh)
                        l += 1
                num = input().strip().lower()
                if num.isdigit() :
                    num = int(num)
                else :
                    continue
                s_music = listt[num-1]
                play(select_music=s_music , play_list=listt)
                

        case "4" :
            
            while True :
                system("cls")
                listt = []
                print("(S)earch            Q(uit)")
                l = 1
                for s in geners_list :
                    print (l , s['music_gener'])
                    l += 1
                num = input().strip().lower()
                if num == "q" :
                    break
                elif num == "s" :
                    search_list = []
                    search_key = input("search : ")
                    for s in geners_list :
                        if search_key in s['music_gener'] :
                            search_list.append(s)
                    if len(search_list) == 0 :
                        print("not found")
                        break
                    k = 1
                    system("cls")
                    print("(Q)uit")
                    for s in search_list :
                        
                        print(f"{k} : {s['music_gener']} ")
                        k += 1
                    
                    select = input().lower().strip()
                    if select == "q" :
                        break
                    else :
                        if select.isdigit() :
                            select = int(select)
                        else :
                            continue

                    if select <= 0 or select > k :
                        print("out of range")
                    else :
                        select_artist = search_list[select-1]
                if num.isdigit() :
                    num = int(num)
                    select_artist = geners_list[num-1]
                system("cls")
                print(f" gener : {select_artist['music_gener']} number of musics : {select_artist['tedadd']}")
                l = 1
                for sh in all_music :
                    if select_artist['music_gener'] == sh['gener'] :
                        print(f"{l}. {sh['artist']} - {sh['name']} | Genre: {sh['gener']} | Album: {sh['album']} ")
                        listt.append(sh)
                        l += 1
                num = input().strip().lower()
                if num.isdigit() :
                    num = int(num)
                else :
                    continue
                s_music = listt[num-1]
                play(select_music=s_music , play_list=listt)
        case "5" :
            break
        case _ :
            continue