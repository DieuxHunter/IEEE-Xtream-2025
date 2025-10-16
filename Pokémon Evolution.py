#Pokémon Evolution
"""Time limit: 2500 ms
Memory limit: 128 MB

You have recently caught N Pokémon and you also have 
M Pokémon candy bars. You can evolve any of your Pokémon by paying 
X candy bars. Alternatively, you can sell any of your Pokémon for a price of 
Y candy bars. You cannot sell an evolved Pokémon.

Compute the maximum number of Pokémon you can evolve.

Standard input
The first line contains 4 integers N M X Y.

Standard output
The output should contain a single integer representing the maximum number of Pokémon you can evolve.

Constraints and notes
1≤N,M,X,Y≤10^9"""


"""Input	
5 10 2 1

Output
5

Explanation
You can evolve all the Pokémon if you use all the available candy.

Input
3 10 4 2

Output
2

Explanation
You can evolve 2 Pokémon using the initial candy. Selling one Pokémon would result in a total of 
10+2=12 candy bars. This is enough to evolve 3 Pokémon, but you wouldn't have 
3 Pokémon left to evolve.

Input
10 3 1 1

Output
6"""


#Solution
def pokemon_evolution(n, m, x, y):
    if n <= 0 or m < 0 or x <= 0 or y <= 0:
        return 0
    
    # Evoluciones posibles con caramelos iniciales
    evol_direct = min(n, m // x)
    
    # Calcular máximo vendiendo algunos Pokémon
    # Total caramelos después de vender (n - e) Pokémon = m + (n - e) * y
    # Costo de e evoluciones = e * x
    # m + (n - e) * y >= e * x
    # m + n * y - e * y >= e * x
    # m + n * y >= e * (x + y)
    # e <= (m + n * y) // (x + y)
    max_evol = (m + n * y) // (x + y)
    
    # Ajustar con el número máximo de Pokémon disponibles
    return min(n, max_evol)

n, m, x, y = map(int, input().split(' '))
answer = pokemon_evolution(n, m, x, y)
print(answer)

"Niceee"