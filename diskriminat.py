print("დაწერე დისკრიმინანტის რიცხვები1011")
a= int (input("a "))
b= int (input("b "))
c= int (input("c "))
op = input("რომელი ფორმულა ").strip()
if op == "old" :
  print ((b*b)-4*(a*c))
elif op == "new" :
  print ((b/2)*(b/2)-(a*c))
else :
  print("error")