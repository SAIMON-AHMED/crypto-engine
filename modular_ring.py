class ModularRing:
    def __init__(self, n):
        if not isinstance(n, int) or n <= 0:
            raise ValueError("Modulus n must be greater than 0")
        self.n = n
        self.counter = 0

    def __iter__(self):
        return self

    def __next__(self):
    
        if self.counter >= self.n:
            raise StopIteration
        
        self.counter += 1
        
        return self.counter - 1


    
    