print("hellow i am ai bot what's ur name")

name= input()

print(f"nice to meet u, {name}")

print("how are u fellin today?(good/bad)")
mood = input().lower()

if mood == "good":
    print("im glad to hear that")
elif mood=="bad":
    print("im sorry to hear that. hope things get better")
else:
    print("i see. sometimes its hard to put feelings ino words")

print(f"it was nice chatin wit u {name} cya")