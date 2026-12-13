import random 

print("lets play coinflip whana play? ")
pasuxi = input("yes or no  ").strip()

if pasuxi not in ("no","yes"):
   print("okay troll bye ")
   exit()
elif  pasuxi == "yes" :
   print("ok lets goo")
elif pasuxi == "no":
    print( "ok byrr")
    exit()

print(" heads or tails")
choose = input("heads or tails : " )
if choose not in ( "heads","tails"):
    print ("troll byee")
#shansebi 

coin_1 = random.choice (['heads', 'tails'])

heads= "heads"
tails  = "tails"

print ("awnser is  " + coin_1)

if choose == heads and coin_1 == tails:
   print("you lost :((")


elif choose == tails and coin_1 == heads:
   print("you losy :((")


elif choose == tails and coin_1 == tails :
   print ("you wonn :))" )


elif choose == heads and coin_1 == heads:
   print("you won:))")

else :
   print("someting went wrong")
 

