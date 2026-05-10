# 🔐 Implementimi i DES One-Round (Python)

## 📌 Përshkrimi i projektit

Ky projekt paraqet një implementim të **një rundi të vetëm të algoritmit DES (Data Encryption Standard)** në gjuhën Python.

Implementimi është i bazuar në strukturën standarde të DES dhe në literaturën:
- *Internet Security – Man Young Rhee*
- Standardi FIPS 46-3 (DES)

Projekti simulon procesin e plotë të një rundi DES duke përfshirë:
- Initial Permutation (IP)
- Funksionin Feistel (E-box, XOR, S-box, P-box)
- Përdorimin e subkey (48-bit)
- Final Permutation (FP)

---

## 👨‍💻 Anëtarët e grupit

- Dren Nitaj  
- Donat Hasani  
- Dren Kelmendi  
- Drenis Bajrami  

---

## 🏗️ Struktura e projektit

DES-ONE-ROUND/
│
├── main.py
├── des_round.py
├── feistel.py
├── sbox.py
├── permutations.py
├── key.py
│
├── data/
│   ├── plaintext.txt
│   └── subkey.txt
│
├── results/
│   ├── output.txt
│   └── trace.txt
│
├── README.md
└── requirements.txt

---

## ⚙️ Si funksionon projekti

### 🔹 Hapat e ekzekutimit

1. Lexohet plaintext 64-bit nga data/plaintext.txt
2. Lexohet subkey 48-bit nga data/subkey.txt
3. Aplikohet Initial Permutation (IP)
4. Ndarja në dy pjesë:
   - L0 (32-bit)
   - R0 (32-bit)
5. Ekzekutohet funksioni Feistel:
   - Zgjerimi (E-box)
   - XOR me subkey
   - S-box substitution
   - P-box permutation
6. Zbatohet një rund DES:

L1 = R0
R1 = L0 XOR f(R0, K)

7. Aplikohet Final Permutation (FP)
8. Rezultati ruhet në results/output.txt
9. Logu i detajuar ruhet në results/trace.txt

---

## 📁 Formati i input-it

### 📄 plaintext.txt
- Duhet të jetë string binar 64-bit
- Përmban vetëm 0 dhe 1

Shembull:

1100101011110000110010101010101011110000110010101111000011001010

### 📄 subkey.txt
- Duhet të jetë string binar 48-bit
- Futet manualisht sipas kërkesës së projektit

Shembull:

101010101011110011001100110011001010101010111100

---

## 📤 Output-i

### 📄 results/output.txt
Përmban ciphertext-in final pas një rundi DES (64-bit).

### 📄 results/trace.txt
Përmban:
- hapat e ekzekutimit
- vlerat ndërmjetëse (debug log)
- informacion për IP, Feistel dhe FP

---

## 🚀 Karakteristikat e projektit

- ✔ Arkitekturë modulare
- ✔ Implementim i saktë i strukturës DES
- ✔ Ndarje e qartë e funksioneve (clean code)
- ✔ Input/output me file system
- ✔ Logging dhe trace për debugging
- ✔ Strukturë e zgjerueshme për 16 runde DES

---

## 🧠 Qëllimi edukativ

Ky projekt është zhvilluar për qëllime mësimore dhe demonstron:
- Strukturën e cipher-it bllok
- Rrjetin Feistel
- Transformimet Substitution-Permutation
- Parimet bazë të kriptografisë moderne

---

## ▶️ Si ekzekutohet

Në terminal:

python main.py