players=[]

with open("bowling.txt","r") as file:
    for line in file:
        line= line.strip().split(";")
        surname=line[0]
        name=line[1]
        score_list=list(map(int,line[2:]))
        final_score=sum(score_list)
        tens = score_list.count(10)
        zeros = score_list.count(0)
        players.append((surname, name, final_score, tens, zeros))
sorted_players=sorted(players, key=lambda x: x[2], reverse=True)
max0=0
max0players=[]
max10=0
max10players=[]
for surname, name, score, zeros, tens in sorted_players:
    print(f"{surname} {name} {score}")
    if zeros > max0:
        max0=zeros
        max0players=[f"{surname} {name}"]
    elif zeros == max0:
        max0players.append(f"{surname} {name}")
    if tens > max10:
        max10=tens
        max10players=[f"{surname} {name}"]
    elif tens==max10:
        max10players.append(f"{surname} {name}")
for player in max10players:
    print(f"{player} has knocked down all the pins {max10} times")

for player in max0players:
    print(f"{player} has missed all the pins {max0} time(s)")

                               


