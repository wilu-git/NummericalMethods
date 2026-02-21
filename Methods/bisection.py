#Referring Formula to this website https://x-engineer.org/bisection-method/
def bisection(function, leftBound, rightBound, Tolerance, Iterations):
    
    result_value = []
    i = 0

    while (i< Iterations):
        midpoint = (leftBound + rightBound)/2
        fLeft = function(leftBound)
        fRight = function(rightBound)
        fMiddle = function(midpoint)

        if (fMiddle == 0):
            result_value.append ([i, leftBound, rightBound, midpoint, fLeft, fRight, fMiddle])
            return result_value
        elif (fMiddle * fLeft < 0):
            rightBound = midpoint
        else:
            leftBound = midpoint
        result_value.append([i, leftBound, rightBound, midpoint, fLeft, fRight, fMiddle])
        i += 1

    return result_value

def function(x):
    return x - 5


def printresults(results):
    print ("Bisection Method Result: \n")
    print ("Iteration | LeftBound |RightBound | Midpoint | f(LeftBound)| f(RightBound)| f(Midpoint)")
    for result in results:
        print (f"{result[0]:<9} | {result[1]:<9} | {result[2]:<9} | {result[3]:<8} | {result[4]:<11} | {result[5]:<12} | {result[6]:<10}") 
    
    print (f"\nApproximate root: {results[-1][3]}")

printresults(bisection(function, 11, 0, 0.01, 10))