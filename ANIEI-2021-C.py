import sys
input = sys.stdin.readline

p = int(input())
a_t = b_t = c_t = d_t = e_t = f_t = 0

for _ in range(p):
    input()
    g = input()
    
    a = g.count('A')
    b = g.count('B')
    c = g.count('C')
    d = g.count('D')
    e = g.count('E')
    f = g.count('F')
    
    print(f"A:{a} B:{b} C:{c} D:{d} E:{e} F:{f}")
    
    a_t += a
    b_t += b
    c_t += c
    d_t += d
    e_t += e
    f_t += f

print(f"TOTAL: A:{a_t} B:{b_t} C:{c_t} D:{d_t} E:{e_t} F:{f_t}")
