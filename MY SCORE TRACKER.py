import matplotlib.pyplot as plt

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
scores = [75, 80, 85, 90, 95, 88, 92]

plt.plot(days,scores)
plt.show()

plt.plot(days,scores)
plt.title('Weekly Scores')
plt.xlabel('Days of the Week')
plt.ylabel('Scores')
plt.grid(True)
plt.ylim(0 ,100)
plt.show()

#STYLE YOUR LINE CHART
plt.plot(days,scores,color = "green",linestyle = "dotted",marker = "o",linewidth = 2)
plt.title('Weekly Scores')
plt.xlabel('Days of the Week')
plt.ylabel('Scores')
plt.grid(True)
plt.ylim(0 ,100)
plt.show()

#DRAW A BAR CHART
plt.barh(days,scores,color = "orange")
plt.title("Weekly Scores")
plt.xlabel("Days of the Week")
plt.ylabel("Scores")
plt.show()

plt.bar(days,scores,color = "pink")
plt.title("Weekly Scores")
plt.xlabel("Days of the Week")
plt.ylabel("Scores")
plt.show()