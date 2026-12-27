import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        maxi = np.max(z)

        normalized = z - maxi 
        
        ans = np.exp(normalized) / np.sum(np.exp(normalized))

        return np.round(ans, 4)
        
