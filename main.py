from random import randint

secret_number = randint(1, 10)

while True:
    son = int(input("Men bir son o'yladim 1 dan o'ngacha.Siz uni toping: "))
    if son == secret_number:
        print("Tabriklayman topdingiz 🙌")
        break
    else:
        print(f"topolmadinigiz.Men o'ylagan son {secret_number} edi")