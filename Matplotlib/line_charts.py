import matplotlib.pyplot as plt

days = ["mon","tue","wed","thu","fri","sat","sun"]
visits = [250,270,300,280,350,400,420]

plt.plot(days, visits)
plt.title("websites traffic over a week")
plt.xlabel("daya of the week")
plt.ylabel("number of visitors")


plt.plot(days,visits,color= "blue",linestyle="--", linewidth=2)
plt.title("website traffic over a week")
plt.xlabel("days of the week")
plt.ylabel("number of visitors")


plt.plot(days,visits,color = "green",linestyle="-",marker="o")
plt.title("website traffic over a week")
plt.xlabel("days of the week")
plt.ylabel("number of visitors")


visits_b = [200,230,250,220,300,320,330]
plt.plot(days,visits,label= "website A",color= "red",marker="o")
plt.plot(days,visits_b,label="website B",color="purple",marker="o")
plt.title("website traffic comparison")
plt.xlabel("days")
plt.ylabel("number of visitors")
plt.legend()
plt.show()