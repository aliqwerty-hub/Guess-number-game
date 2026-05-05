from random import randint

secret_number = randint(1, 10)
x = 0  
max_attempts = 3

print("Men bir son o'yladim 1 dan 10 gacha. Siz uni toping.")

while x < max_attempts:
    try:
        son = int(input(f"{x+1}-urinish. Sonni kiriting: "))
    except ValueError:
        print("Iltimos, son kiriting.")
        continue
    
    x += 1  

    if son == secret_number:
        print(f"Tabriklayman! {x}-urinishda topdingiz 🙌")
        break
    elif son < secret_number:
        print("Men o'ylagan son kichikroq (Siz o'ylagan son kichik).")
    else:
        print("Men o'ylagan son kattaroq (Siz o'ylagan son katta).")
    
    # Check if they have attempts left
    if x == max_attempts and son != secret_number:
        print(f"Siz yutqazdingiz. Men o'ylagan son {secret_number} edi.")
        break
