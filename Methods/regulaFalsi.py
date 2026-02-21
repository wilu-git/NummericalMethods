#Regula Falsi Method

#Parameters (function, a, b)
#where a and b are the endpoints of the interval and should not be equal 

def regulaFalsi(f, a, b, iteration):

    result = []

    # if (f(a) * f(b) < 0):
    #     return ("Invalid Function")
    

    #regula falsi formula
    for i in range(iteration):
        c = a - (f(a) * (b - a) / (f(b) - f(a)))   

        #conditions 
        if (f(c) * f(a) < 0): 
            b = c
        else: 
            a = c
        a, b, c, fa, fb, fc = (round(x, 5) for x in (a, b, c, f(a), f(b), f(c)))

        result.append([i+1, a, b, c, fa, fb, fc])
        
    return result

def f(x): 
    return (x**3)-x-2


def printresult(results):
    print("Regula Falsi / False Point Method Implementation: ")
    print(f"I  |    a      |     b     |    c      |   f(a)    |   f(b)    |   f(c)   ")

    for result in results:
        print(f"{result[0]:<3}| {result[1]:<10}| {result[2]:<10}| {result[3]:<10}| {result[4]:<10}| {result[5]:<10}| {result[6]:<10} ")

printresult(regulaFalsi(f, 1, 2, 5))