def bölücü(n):
    k=0
    for i in range(n):
        k+=i*(n**i)
    m=(2*k)/(n*(n-1))
    print(m)

n=int(input("Değer gir: "))

bölücü(n)