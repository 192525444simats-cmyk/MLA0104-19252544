from itertools import permutations

chars = ('S', 'E', 'N', 'D', 'M', 'O', 'R', 'Y')

user_input = input("Enter YES to solve: ")

if user_input.upper() == "YES":
    for combo in permutations(range(10), 8):
        S, E, N, D, M, O, R, Y = combo

        if S == 0 or M == 0:
            continue

        val1 = 1000*S + 100*E + 10*N + D
        val2 = 1000*M + 100*O + 10*R + E
        val3 = 10000*M + 1000*O + 100*N + 10*E + Y

        if val1 + val2 == val3:
            print("Solution Found")
            print("SEND =", val1)
            print("MORE =", val2)
            print("MONEY =", val3)
            break
else:
    print("Program Stopped")
