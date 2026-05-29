# tambahin fitur kesulitan atau difficulty
# solve problem pertanyaan berulang pake selectedDiff dan selectedQuestions

import random

# functions
def pilihDiff():
    pilihan = int(input("pilih 1 - 2: "))
    while pilihan > 3 or pilihan < 1:
        pilihan = int(input("pilih 1 - 2: "))
    return pilihan

def cekJawaban(jawaban, kunciJawaban, nyawa, selectedQues, question):
    if jawaban.lower() == kunciJawaban:
        print("| benar! |")
        selectedQues.pop(question)
    else:
        nyawa -= 1
        print("| salah! |")
    return nyawa  
    
def nanya(question):
    print("+======================================+")
    print(question)
    jawaban = input("masukkan jawaban: ")
    return jawaban

# data
questions = {
    "mudah" : {
        "Apa sungai terpanjang di dunia? ": "sungai nil",
        "Siapa yang melukis Mona Lisa? ": "leonardo da vinci",
        "Berapakah akar kuadrat dari 64? ": "8",
        "2 + 2 = ?":"4"
    },
    "medium" : {
        "Apa ibu kota Portugal? ": "lisbon",
        "Apa simbol kimia untuk perak? ": "ag",
        "Berapa kali tubuh manusia bernapas setiap hari? ": "20000",
        "Apa baris pertama dari novel terkenal \"Moby Dick\"? " : "panggil aku ismail"
    },
    "hard" : {
        "siapa penulis novel the alchemist? ": "paulo coelho",
        "material yang bisa menghantarkan lisrik dengan baik disebut.. " : "konduktor",
    },
}

difficultyMap = {
    1 : "mudah",
    2 : "medium",
    3 : "hard",
}

print("== Pilih tingkat kesulitan ==")
for key, val in difficultyMap.items():
    print(f"{key}. {val}")

pilihan = pilihDiff()

selectedDiff = difficultyMap[pilihan]
selectedQues = questions[selectedDiff]

question = random.choice(list(selectedQues.keys()))
kunciJawaban = selectedQues[question]

nyawa = 3
     
print(f"nyawa {nyawa}/3") 

while nyawa > 0 and len(selectedQues) > 0:
    question = random.choice(list(selectedQues.keys()))
    kunciJawaban = selectedQues[question]
    
    jawaban = nanya(question)

    nyawa = cekJawaban(jawaban, kunciJawaban, nyawa, selectedQues, question)  
    
    print(f"nyawa {nyawa}/3") 
    
if nyawa > 0:
    print("LU MENANGGG!")
else:
    print("awoakwoka nyawa lu abis")
