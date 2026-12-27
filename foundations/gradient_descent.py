class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = init 
        f = x ^ 2
        
        lr = learning_rate 

        for _ in range (iterations) :
            fx= 2 * x
            x = x - lr * fx 
        

        return round(x,5) 