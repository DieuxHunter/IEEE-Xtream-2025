"""Comillas triples para comentarios multilínea
comentarios de una sola línea con un #"""

#AENEAS' CRYPTOGRAPHIC DISC (4th c. B.C.-> Siglo 4 Antes de Cristo)
"""
Time limit: 3000 ms
Memory limit: 64 MB
Difficulty: Easy

Aeneas' cryptographic disc was a bronze disc with 24 holes
(one for each letter of the Greek alphabet) on the periphery and one in the center.
The sender formed the message by passing a thin thread through the holes of the
relevant letters and the receiver read it by removing the thread and noting the letters
from right to left.

Given the specifications of a disc created for the Latin alphabet, 
you are requested to calculate the length of the thread.
"""
#ASSUMPTIONS (Supisiciones)
"""All letters have the same and exact distance from the center of the disc, as given in the input
The thread is so small, that its width doesn't change the result
Each letter hole is ideal and so small that while the thread can pass successfully only at the center of the hole, it doesn't change the result, even if it passes numerous times.
The disc is so thin, that every time the thread turns in a letter hole from front to the back of the disc and vice versa, it doesn't affect the overall result
The thread always starts from the center of the disc and goes towards the first letter, then the second one, etc
In case, we have multiple consecutive equal letters then only the first one is used"""

"""The first line contains a single integer, the distance between the center of the disc
and each letter (all letters have the same distance from the center), within the range 
[1,100] cm. Each of the next 26 lines has one capital English letter
(not necessarily in alphabetical order) followed by a decimal number,
the angle in degrees of the letter from the x-axis, counterclockwise within the range 
[0.0,360.0). For example, in the image above, you can see letter A is on 90 degrees and 
C is on about 60 degrees.

Finally, the last line contains a phrase or paragraph in English, with maximum length of 
10^6 characters. This phrase/paragraph may contain spaces, punctuation marks or other
non English letters which you must ignore. You should use only English letters,
small or capital, in order to calculate the final length of the thread,
where small letters are auto transformed into capital ones.
"""
#STANDARD OUTPUT (Salida Estandard)
"""You should print a single integer, which is the length in cm of the thread needed to express
the message given in the input as stated above as a decimal, rounded up to the next integer
number. Thread starts from point (0,0) and ends at the final given letter.
"""

#Constraints and notes (Restricciones y Notas)
"""High precision variables might be needed for you floating point operations
(e.g. in C/C++ using double is preferred)"""

#SOLUCION
def knapsack(c, n, weights, values):
    dp = [0] * (c + 1)
    for i in range(n):
        for j in range(c, weights[i] - 1, -1):
            dp[j] = max(dp[j], dp[j - weights[i]] + values[i])
    return dp[c]

# Leer número de casos de prueba
t = int(input())

# Procesar cada caso de prueba
for _ in range(t):
    # Leer capacidad y número de gadgets
    c, n = map(int, input().split())
    
    # Leer pesos y valores de los gadgets
    weights = []
    values = []
    for _ in range(n):
        w, f = map(int, input().split())
        weights.append(w)
        values.append(f)
    
    # Calcular y imprimir el máximo poder de combate
    result = knapsack(c, n, weights, values)
    print(result)

    "Metiendo en la plataforma me dio todo bien :3"
    "Esto es raro, al otro día que lo corrí por algún motivo ahora"
    "no me da todo Ok si no que ayer me daba como código 1 y todo ok"
    "ahora sale codigo 0 y si recargo me carga como ok"
    "no sé si es la plataforma"


    "Resulta que ya no aparece el ejercico en la página :v wtfff???"