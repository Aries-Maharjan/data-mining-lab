##MinMax scaling
import numpy as np
x = np.array([1,7,9,12,99])
x1 = 0
x1 = (x - np.min(x)) / (np.max(x) - np.min(x))
print("After MinMax Scaling:", x1)

##Z-Score scaling
import numpy as np
x = np.array([1,7,9,12,99])
x1=0
x1 = (x - np.mean(x)) / np.std(x)
print("After Z-score scaling :", x1)

##Robust Scaling
import numpy as np
x = np.array([1,7,9,12,99])
x1 = 0
iqr = np.percentile(x,75) - np.percentile(x,25)
x1 = (x - np.median(x))/iqr
print("After Robust Scaling =", x1)

##Decimal Scaling
import numpy as np
x = np.array([1,7,9,12,99])
x1= 0
j = len(str(np.max(x)))
x1 = x/10**j
print("After decimal Scaling =", x1)
