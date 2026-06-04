##Mean, standard deviation using numpy
# import numpy as np 
# data = np.array([2,3,4,7,2,1])
# mean = np.mean(data)
# std = np.std(data)
# values, counts = np.unique(data, return_counts=True)
# mode = values[np.argmax(counts)]
# print("Mean = ", mean)
# print("Standard Deviation = ", std)
# print("Mode =", mode)

# # ##Range, IQR using numpy
# import numpy as np
# data = np.array([30,35,40,45,50,55,60,70])
# range_value = np.max(data)-np.min(data)
# print("Range =", range_value)

# #Normal method
# q3 = np.percentile(data, 75)
# q1 = np.percentile(data, 25 )
# iqr = q3-q1
# print("Inter-Quartile Range = ",iqr)

#Weibull method
# q3 = np.percentile(data, 75,method="weibull")
# q1 = np.percentile(data, 25,method="weibull")
# iqr = q3-q1
# print("Inter-Quartile Range = ",iqr)

# # #Midpoint method
# q3 = np.percentile(data, 75, method="midpoint")
# q1 = np.percentile(data, 25,method="midpoint")
# iqr = q3-q1
# print("Inter-Quartile Range = ",iqr)

#Find the euclidean, manhattan, cosine similarity
#and minkowski distance(p=3) of(create separate function for each)
#2,3,4,5,9 and 12,3,6,7,12

# import numpy as np
# p1  = np.array([2,3,4,5,9])
# p2  = np.array([12,3,6,7,12])
# euclidean =np.sqrt(np.sum((p1-p2)**2))
# print("Euclidean distance = ", euclidean)
# manhattan = np.sum(np.absolute(p1-p2))
# print("Manhattan = ", manhattan)

# import numpy as np

# def minkowski(a,b):
#     a = np.array(a)
#     b  = np.array(b)
#     return np.sum(np.abs(a-b)**3)**(1/3)

# a = [2,3,4,5,9]
# b = [12,3,6,7,12]
# distance = minkowski(a,b)
# print("Minkowski distance = ", distance)


#WAP to find a SMC, Jaccard similarity between [1,0,1,0,0,0] and [1,0,1,1,0,1]
# import numpy as np
# def smc(a,b):
#     a = np.array(a)
#     b= np.array(b)
#     matches = np.sum(a==b)
#     return matches/len(a)

# A = [1,0,1,0,0,0]
# B = [1,0,1,1,0,1]
# print("SMC =", smc(A,B))

# def Jaccard_sim(a,b):
#      a = np.array(a)
#      b= np.array(b)

#      m11= np.sum((a==1) & (b==1))
#      m10= np.sum((a==1) & (b==0))
#      m01= np.sum((a==0)& (b==1))

#      return m11/(m11+m10+m01)
# A = [1,0,1,0,0,0]
# B = [1,0,1,1,0,1]
# print("Jaccard Similarity =", Jaccard_sim(A,B))

#Explain slicing/ broadcasting/ vectorization with code.
import numpy as np

# arr = np.array([10, 20, 30, 40, 50, 60])

# print(arr[1:4])
# print(arr[:3])
# print(arr[3:])
# print(arr[::2])

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6],
#                 [7, 8, 9]])

# print(arr[0:2, 1:2])

# import numpy as np

# arr = np.array([1, 2, 3, 4])

# result = arr + 10
# print(result)

# A = np.array([[1, 2, 3],
#               [4, 5, 6]])

# B = np.array([10, 20, 30])

# print(A + B)

# import numpy as np

# arr = np.array([1, 2, 3, 4])

# result = arr * 2
# print(result)


# arr = np.array([1, 2, 3, 4, 5])

# print(np.sqrt(arr))

    



