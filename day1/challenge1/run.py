huidig_nummer_wijzer =  50
aantal_keren_geland_nul = 0
lijst_instructies = open("./invoer.txt", "r").read().split("\n")
print(lijst_instructies)

for instructie in lijst_instructies:
    print(f"instructie: {instructie}")
    if instructie[0] == "L":
        print("Turning left")
        huidig_nummer_wijzer = huidig_nummer_wijzer - int(instructie[1:])
        while huidig_nummer_wijzer < 0:
            huidig_nummer_wijzer = huidig_nummer_wijzer + 100
    if instructie[0]=="R":
        print("Turning right")
        huidig_nummer_wijzer = huidig_nummer_wijzer + int(instructie[1:])
        while huidig_nummer_wijzer > 99:
            huidig_nummer_wijzer = huidig_nummer_wijzer - 100
    print(f"Nieuwe stand van wijzer: {huidig_nummer_wijzer}")
    print("----")

    if huidig_nummer_wijzer == 0:
        aantal_keren_geland_nul = aantal_keren_geland_nul + 1
    
print(f"aantal_keren_geland_nul: {aantal_keren_geland_nul}")