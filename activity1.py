temprature=int(input("What is today's temprature?"))
if temprature <20:
    print("it is cold today, wear a jacket")
else:
    print("it is hot today, wear a T-shirt")

is_raining=input("is it raining?")
if is_raining=="yes":
    print("it is raining today bring an umbrella")

is_windy=int(input("what is the wind speed today?"))
if is_windy >20:
    print("it is windy today wear a windbreaker")
else:
    print("it is calm today no need for a windbreaker")

puddles=input("is there puddles today?")
if puddles=="yes":
    print("wear boots today there are puddle outside")
else:
    print("wear normal shoes there are no puddles outside")

print("the temprature today is:",temprature)
print("is it rainy today:",is_raining)
print("the wind speed today is:",is_windy)
print("are there puddles today:",puddles)
