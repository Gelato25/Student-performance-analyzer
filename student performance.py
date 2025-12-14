import numpy as np
marks = np.array([ 
    [78, 85, 90],
    [60, 65, 70], 
    [45, 50, 40], 
    [88, 92, 95], 
    [30, 35, 25] ])
marks.shape
total_marks=marks.sum(axis=1)
average_marks=marks.mean(axis=1)
highest_marks=average_marks.max()
lowest_marks=average_marks.min()
passed_students=average_marks>=50
min_marks = marks.min(axis=0)
max_marks = marks.max(axis=0)
normalized_marks = (marks - min_marks) / (max_marks - min_marks)
weights = np.array([0.3, 0.3, 0.4])
performance_score = normalized_marks @ weights
performance_percentage = performance_score * 100

for i in range(len(average_marks)):
    print(f"Student {i+1}") 
    print("Average:", average_marks[i]) 
    print("Performance Percentage:", round(performance_percentage[i], 2), "%")
    print("Status:", "Pass" if average_marks[i] >= 50 else "Fail")
