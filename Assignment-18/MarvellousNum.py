def ChkPrime(Value):
    Fact = 0

    for i in range(1,Value + 1):
        if(Value % i == 0):
            Fact = Fact + 1

    if((Value % 1 == 0) and (Fact <= 2)):
        return True
    else:
        return False