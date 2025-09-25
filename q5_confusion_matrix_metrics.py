import numpy as np

conf_matrix = np.array([
    [5, 10, 5],
    [15, 20, 10],
    [0, 15, 10]
])

classes = ["Cat", "Dog", "Rabbit"]

precisions, recalls = [], []

for i in range(3):
    TP = conf_matrix[i,i]
    FP = conf_matrix[:,i].sum() - TP
    FN = conf_matrix[i,:].sum() - TP
    precision = TP / (TP + FP) if (TP+FP) else 0
    recall = TP / (TP + FN) if (TP+FN) else 0
    precisions.append(precision)
    recalls.append(recall)
    print(f"{classes[i]}: Precision={precision:.3f}, Recall={recall:.3f}")

macro_precision = sum(precisions)/3
macro_recall = sum(recalls)/3

TP_sum = np.trace(conf_matrix)
precision_micro = TP_sum/conf_matrix.sum()
recall_micro = precision_micro

print("Macro Precision:", macro_precision)
print("Macro Recall:", macro_recall)
print("Micro Precision:", precision_micro)
print("Micro Recall:", recall_micro)