import numpy as np
import math 
from numpy.typing import NDArray


class Solution:
    
    def sigmoid(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        e = math.e 
        ans =  1 / (1 + pow(e,(-z)))
        return np.round(ans , 5)
        

    def relu(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        ans = np.maximum( 0 , z )
        return ans 
