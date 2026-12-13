
# პროგრამამ უნდა დაბეჭდოს შესაბამისი კვირის დღე:
# 1 — Monday
# 2 — Tuesday
# 3 — Wednesday
# 4 — Thursday
# 5 — Friday
# 6 — Saturday
# 7 — Sunday
# თუ შეყვანილი რიცხვი 1-ზე ნაკლები ან 7-ზე მეტია, დაბეჭდოს Invalid day.
print("1-monday  2-tuesday  3- wensday  4- thursday  5-friday  6- saturday  7- sunday")
week_day= int(input("choose day 1-7: "))
if week_day == 1 :
    print ("you choose monday")
elif week_day == 2 :
    print ("you choose tuesday")
elif week_day == 3 :
    print ("you choose wensday")
elif week_day == 4 :
    print ("you choose thursday")
elif week_day == 5 :
    print ("you choose friday")
elif week_day == 6:
    print ("you choose saturday")
elif week_day == 7 :
    print ("you choose sunday")
else :
    print("error8")
# დავალება NO2

# მომხმარებელმა შეიყვანოს პროდუქტის საწყისი ფასი.
price= int(input("write price "))
# პროგრამამ უნდა განსაზღვროს ფასდაკლება:

# თუ ფასი 500 ლარზე მეტია, ფასდაკლება არის 20%.
if price >= 500 :
    print ("your discount is 20%")
# თუ ფასი 200-დან 500 ლარამდეა, ფასდაკლება არის 10%
elif price >= 200:
    print("your discount is 10%")
# თუ ფასი 200 ლარზე ნაკლებია, ფასდაკლება არ მოქმედებს.
elif price <=200:
    print("you have no dicount ")
# დავალება NO3
# მომხმარებელმა შეიყვანოს მთელი რიცხვი.
num= int(input("enter your number "))
# პროგრამამ უნდა განსაზღვროს:
if num % 2 == 0:
    print("your number is even")
# თუ რიცხვი ლუწია — Even.
else :
    print ("print your number is odd")
# თუ რიცხვი კენტია — Odd.
# გამოიყენეთ % ოპერატორი.