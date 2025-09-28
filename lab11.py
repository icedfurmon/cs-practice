def check_files_first(file_names):
    try:
        for file in file_names:
            file.seek(0)
        return True
    except (ValueError, IOError) as e:
        print(f"error: file content is not accessible. {e}")
        return False


def music(music_file):
    music_records={}
    for lines in music_file:
        if not lines.strip():
            continue
        line=lines.strip().split(";")
        song_name=line[0]
        artist_or_group=line[1]
        genres=line[2:]
        music_records[song_name]={"artist_or_group": artist_or_group, "genres":genres}
    return music_records

def user(user_file):
    user_records={}
    for lines in user_file:
        if not lines.strip():
            continue
        line=lines.strip().split(";")
        username=line[0]
        preferred_genres=line[1:]
        if len(preferred_genres)!=2:
            print(f"skipping user {username}:expected 2 genres, but found {len(preferred_genres)}")
            continue
        user_records[username]={"preferred_genres":preferred_genres}
    return user_records
   

def recommendation(user_records, music_records):
    for username, preference in user_records.items():
        preferred_genre1, preferred_genre2 = preference["preferred_genres"]
        user_songs=[]
       
        for song_name, detail in music_records.items():
            if preferred_genre1 in detail["genres"] and song_name not in user_songs :
                user_songs.append(song_name)

        for song_name, detail in music_records.items():
            if preferred_genre2 in detail["genres"] and song_name not in user_songs :
                user_songs.append(song_name)
       
       
        print(f"{username} (N of songs: {len(user_songs)}):")
        for song in user_songs:
            print(f"- {song}")

with open("music.txt", "r") as music_file, open("users.txt","r") as user_file:
    if not check_files_first([music_file, user_file]):
        exit()
    music_records=music(music_file)
    user_records=user(user_file)
    if not music_records:
        print("error: 'music.txt' contains no songs")
        exit()
    if not user_records:
        print("error: 'users.txt' contains no users")
        exit()
    recommendation(user_records,music_records)