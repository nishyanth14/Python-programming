import matplotlib.pyplot as plt

categories = ["math", "science", "English", "History", "Geography"] # x_axis
scores = [88, 92, 74, 65, 56] #y_axis

plt.bar(categories, scores,color = "blue")
plt.xlabel("subjects")
plt.ylabel("scores")
plt.title("Exams scores by subjects")

plt.grid()
plt.show()q1