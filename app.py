userinput = input("Digite uma Palavra/Frase\n")


inputlist = list(userinput)

def count_character():
    A = 0
    B = 0
    C = 0
    D = 0
    E = 0
    F = 0
    G = 0
    H = 0
    I = 0
    J = 0
    K = 0
    L = 0
    M = 0
    N = 0
    O = 0
    P = 0
    Q = 0
    R = 0
    S = 0
    T = 0
    U = 0
    V = 0
    W = 0
    X = 0
    Y = 0
    Z = 0
    for i in userinput:
        match(i):
            case "a" | "A":
                A += 1
            case "b" | "B":
                B += 1
            case "c" | "C":
                C += 1
            case "d" | "D":
                D += 1
            case "e" | "E":
                E += 1
            case "f" | "F":
                F += 1
            case "g" | "G":
                G += 1
            case "h" | "H":
                H += 1
            case "i" | "I":
                I += 1
            case "j" | "J":
                J += 1
            case "k" | "K":
                K += 1
            case "l" | "L":
                L += 1
            case "m" | "M":
                M += 1
            case "n" | "N":
                N += 1
            case "o" | "O":
                O += 1
            case "p" | "P":
                P += 1
            case "q" | "Q":
                Q += 1
            case "r" | "R":
                R += 1
            case "s" | "S":
                S += 1
            case "t" | "T":
                T += 1
            case "u" | "U":
                U += 1
            case "v" | "V":
                V += 1
            case "w" | "W":
                W += 1
            case "x" | "X":
                X += 1
            case "y" | "Y":
                Y += 1
            case "z" | "Z":
                Z += 1
    counted_tuple = (
    ("A", A),
    ("B", B),
    ("C", C),
    ("D", D),
    ("E", E),
    ("F", F),
    ("G", G),
    ("H", H),
    ("I", I),
    ("J", J),
    ("K", K),
    ("L", L),
    ("M", M),
    ("N", N),
    ("O", O),
    ("P", P),
    ("Q", Q),
    ("R", R),
    ("S", S),
    ("T", T),
    ("U", U),
    ("V", V),
    ("W", W),
    ("X", X),
    ("Y", Y),
    ("Z", Z),
    )
    return counted_tuple

counted_tuple = count_character()

def sort(counted_tuple):
    counted_list = list(counted_tuple)
    for n in range(len(counted_list)):
        for i in range(len(counted_list)-1):
            if counted_list[i][1] > counted_list[i+1][1]:
                pass
            else:
                counted_list[i],counted_list[i+1] = counted_list[i+1],counted_list[i]
    return counted_list

sorted_list = sort(counted_tuple)

def remove_zero(sorted_list):
    result = []
    for i in sorted_list:
        if i[1] != 0:
            result.append(i)
        else:
            pass
    return result

answer = remove_zero(sorted_list)

print(f"Tupla Contada:\n{counted_tuple}\n")
print(f"Lista Ordenada:\n{sorted_list}\n")
print(f"Resposta:\n{answer}")