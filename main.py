num = int(input("Enter a number and don't type 67: "))
count = 0
while num != 0:
    num = num // 10
    count += 1
print("Total digits:", count)
print("How intruiging!")
print("Bye now!")
if num == "67": 
    print("How dare you enter 67. Happy detention!")
if count <= 10:
    print("You used less than ten digits!")
elif count <= 20:
    print("You used less than 20 digits, but more than 10.")
elif count <= 50:
    print("You used less than 50 digits, but more than 20.")
elif count <= 100:
    print("You used less than 100 digits, but more than 50.")
else:
    print("Your number is over 100.")
print("How intruiging!")
print("Bye now!")