##MinMaxScaling
from sklearn.preprocessing import MinMaxScaler
import numpy as np
data = np.array([[1, 7, 9, 12, 99]]).reshape(-1,1)
scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(data)
print("MinMax Scaled data :", scaled_data.flatten())

##Z-Score Scaling
from sklearn.preprocessing import StandardScaler
import numpy as np
data = np.array([[1, 7, 9, 12, 99]]).reshape(-1,1)
scaler = StandardScaler()
scaled_data = scaler.fit_transform(data)
print("Z-Score Scaled data :", scaled_data.flatten())

##Robust Scaling
from sklearn.preprocessing import RobustScaler
import numpy as np
data = np.array([[1, 7, 9, 12, 99]]).reshape(-1,1)
scaler = RobustScaler()
scaled_data = scaler.fit_transform(data)
print("Robust Scaling data :", scaled_data.flatten)
