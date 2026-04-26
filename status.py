#kirjuta Python programm, mis kontrollib kliendi staatust tema kulutuste põhjal. 
#Tingimused. 
# Kui klient on kulutanud vähemalt 5000 €, siis tema status on Platinum
# Kui vähemalt 1000 €. siis on ta Gold
# Kui 500 € - Silver
# Kui 100 € - Bronze
# Kui vähem kui 100 € - Tavaline klient

spent = int(input("Kui palju raha sa meie juures kulutasid?"))

# if spent >= 5000:
#     print("Platinum")
# elif spent >= 1000:
#     print("Gold")
# elif spent >= 500:
#     print("Silver")
# elif spent >= 100:
#     print("Bronze")
# else:
#     print("Tavaline klient")

if spent < 100:
    print("Tavaline klient")
elif spent >= 100 and spent < 500:
    print("Bronze")
elif spent >= 500 and spent < 1000:
    print("Silver")
elif spent >= 1000 and spent < 5000:
    print("Gold")
else:
    print("Platinum")