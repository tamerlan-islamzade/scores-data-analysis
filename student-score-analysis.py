import pandas as pd

student_data=pd.read_csv("scores.csv")

#calculate average score for each student
student_data["Average"]=(student_data[["Physics","Math","English"]].sum(axis=1))//3

#find the student who has the lowest physics score
lowest_physics_idx=student_data["Physics"].idxmin()

#print chosen student
print(student_data.loc[lowest_physics_idx])

#delete the chosen student
student_data=student_data.drop(lowest_physics_idx)

student_data.to_csv("updated-scores.csv")