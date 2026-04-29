heroi = {
    "nome": "Joseph",
    "nivel": 10,
    "força": 500,

}
import random
random_number = random.randint(1, 1000)
if heroi["força"] >= random_number : 
    print(f"Abriu a porta!")
else:
    print(f"Herói fraco!")