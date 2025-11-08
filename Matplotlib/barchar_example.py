import matplotlib.pyplot as plt

categories = ["maths","science","english","history","geography"]
scores = [88,92,80,75,85]

plt.bar(categories,scores,color = "orange")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.title("Exam score by subjects")

plt.grid()
plt.show()