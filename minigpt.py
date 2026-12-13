name= input("what shoud we call you: ")
print("hello",name)
print("math,questions")
op= input("what do you whant help with : ").strip()
if op not in ("math","questions"," math "," questions "," math"," questions","math ","questions ") :
   print("stop trolling") 
   exit()
if op == "math" or " math"or "math " or " math ":
    print("okay ill help you",name)
c= int(input("how many numbers is in problem choose between 2-3 "))

if c== 2 :
   i = int(input("first number ; "))
   i2 = int(input("second number ; "))
   opp= input("choose:+,-,*,/ : ")
   if opp == "+":
       print(i,"+",i2,"=") 
       print(i+i2)
   elif opp == "-":
       print(i,"-",i2,"=") 
       print(i-i2)
   elif opp == "*":
       print(i,"*",i2,"=") 
       print(i*i2)
   elif opp == "/":
       print(i,"/",i2,"=") 
       print(i/i2)
   else : 
       print ("error")

# elif c== 3 :
if c== 3 :
   i1 = int(input("first number ; "))
   i23 = int(input("second number ; "))
   i3 = int(input("third number ; "))
   opp= input("choose first symbol:+,-,*,/ : ")
   opp2= input("choose second symbol:+,-,*,/ : ")
   if opp == "+" and opp2 == "+" :
    print(i1,"+",i23,"+",i3,"=")
    print(i1+i23+i3)

   elif opp == "-"and opp2 == "-" :
    print (i1,"-",i23,"-",i3,"=")
    print(i1-i23-i3)

   elif opp == "*" and opp2 =="*":
      print(i1,"*",i23,"*",i3,"=")
      print(i1*i23*i3)
      
   elif opp == "/" and opp2 == "/":
    print(i1,"/",i23,"/",i3,"=")
    print(i1/i23/i3)

   elif opp == "+" and opp2 == "-" :
    print(i1,"+",i23,"-",i3,"=")
    print(i1+i23-i3)
    
   elif opp == "-"and opp2 == "+" :
    print (i1,"-",i23,"+",i3,"=")
    print(i1-i23+i3)

   elif opp == "*" and opp2 =="/":
      print(i1,"*",i23,"/",i3,"=")
      print(i1*i23/i3)
   
   elif opp == "/" and opp2 == "*":
    print(i1,"/",i23,"*",i3,"=")
    print(i1/i23*i3)

   else :  
      print ("error")

elif c== 4 :
   i1 = int(input("first number ; "))
   i2 = int(input("second number ; "))
   i3 = int(input("third number ; "))
   i4= int(input("forth number ; "))
   opp= input("choose first symbol:+,-,*,/ : ")
   opp2= input("choose second symbol:+,-,*,/ : ")
   opp3= input("choose second symbol:+,-,*,/ : ")

   if opp == "+" and opp2== "+" and opp3 == "+" :
      print(i1,"+",i2,"+",i3,"+",i4,"=")
      print(i1+i2+i3+i4)
  
   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)
   
   elif opp == "/" and opp2== "/" and opp3 == "/" :
      print(i1,"/",i2,"/",i3,"/",i4,"=")
      print(i1/i2/i3/i4)   

   elif opp == "*" and opp2== "*" and opp3 == "*" :
      print(i1,"*",i2,"*",i3,"*",i4,"=")
      print(i1-i2-i3-i4)
   
   elif opp == "-" and opp2== "-" and opp3 == "+" :
      print(i1,"-",i2,"-",i3,"+",i4,"=")
      print(i1-i2-i3+i4)

   elif opp == "-" and opp2== "+" and opp3 == "+" :
      print(i1,"-",i2,"+",i3,"+",i4,"=")
      print(i1-i2+i3+i4)   

   elif opp == "+" and opp2== "+" and opp3 == "-" :
      print(i1,"+",i2,"+",i3,"-",i4,"=")
      print(i1+i2+i3-i4)

   elif opp == "-" and opp2== "+" and opp3 == "-" :
      print(i1,"-",i2,"+",i3,"+",i4,"=")
      print(i1-i2+i3-i4)

   elif opp == "/" and opp2== "/" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

   elif opp == "-" and opp2== "-" and opp3 == "-" :
      print(i1,"-",i2,"-",i3,"-",i4,"=")
      print(i1-i2-i3-i4)

















# elif c== 5 :

# # else :
# #     print("error")
# # o = input("write your math question")


# opp= input("choose:+,-,*,/")

