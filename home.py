#H-1
san = 1

while san <= 10:
    print(san)
    san = san + 1
#H-2
san = 1

while san <= 20:
    if san % 2 == 0:
        print(san)
    san = san + 1
#H-3
for san in range(1, 6):
    print(f"{san} nin kvadrati: {san ** 2}")
#H-4
san = 10

while san >= 1:
    print(san)
    san = san - 1
#H-5
while True:
    san = int(input("San kiritin: "))
    if san == 0:
        print("Dastur tugadi!")
        break
    elif san > 0:
        print("Musbat son")
    else:
        print("Manfiy son")
#H-6
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]

for ati in names:
    if ati == "Sardor":
        break
    print(ati)
#H-7
numbers = [5, -3, 8, -1, 10, 4]

for san in numbers:
    if san < 0:
        continue
    print(san)
#H-8
numbers = [10, 20, 30, 50, 40, 15]
a = 0

for san in numbers:
    a =a + san
    print(a)
    if a > 100:
        print("Jiyindi 100 denn asdi!")
        break
#H-9
while True:
    print("1. Salem")
    print("2. Shigiw")

    tanlaw = input("Tanlan: ")

    if tanlaw == "1":
        print("Salem!")
    elif tanlaw == "2":
        print("Dastur tugadi!")
        break
#H-10
sanlar = [10, -5, 20, 0, 30, -8, 40]

for san in sanlar:
    if san < 0:
        continue
    if san == 0:
        break
    print(san)

