import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt

data = pd.read_csv("students.csv", delimiter=",")

print(data)

#make a search by unique student id function
def search_by_student_id(student_id):
    student_id = str(student_id) #make student id into a string (i.e. S001)

    result = data[data["student_id"] == student_id]

    #in case no student id is found
    if result.empty:
        print("Student_ID doesn't exist.")
    else:
        print(result.to_string(index=False))

#test search by student id
search_by_student_id("S001")

#make a function to search by sleep hours a student gets
def search_by_sleep_hours(sleep_hours):
    sleep_hours = float(sleep_hours)

    result = data[data["sleep_hours"].round(1) == round(sleep_hours, 1)]

    if result.empty:
        print("No students found that slept that amount of hours.")
    else:
        print(f"Students who slept about {sleep_hours} hours.")
        print(result.to_string(index=False))

#test search by sleep hours
search_by_sleep_hours(5.9)

#make a function to analyze sleep time hours within a range, including average sleep time
def analyze_sleep_hours_range(min_sleep_hours, max_sleep_hours):

    #set range boundries
    result = data[(data["sleep_hours"] >= min_sleep_hours) & (data["sleep_hours"] <= max_sleep_hours)]

    if result.empty:
        print("No students found within that sleep range.")
        return
    print(f"Students sleeping{min_sleep_hours} to {max_sleep_hours} hours:")
    print(f"Number of student: {len(result)}") #counts how many students slept within the range

    #calculating average sleep time
    average_sleep_hours = result["sleep_hours"].mean()
    print(f"Average sleep time: {average_sleep_hours:.2f} hours.")

    #print stress level ;ercentages per average screen time
    print("\nStress level percentages:")
    stress_level = (result["stress_level"].value_counts(normalize=True) * 100)

    print(stress_level.round(1))

#test average sleep time and stress level
analyze_sleep_hours_range(5, 9)

#creating a histogram of sleep hours
sleep_values = data["sleep_hours"].dropna()
sleep_max = int(np.ceil(sleep_values.max()))
sleep_bins = np.arange(0, sleep_max + 2, 1)

#plotting histogram
plt.figure(figsize=(8, 5))
plt.hist(sleep_values, bins=sleep_bins, edgecolor="black", color="pink")
plt.xlabel("Sleep Hours")
plt.ylabel("Number of Students")
plt.title("Distribution of Student Sleep Hours")
plt.xticks(sleep_bins)
plt.grid(axis="y", alpha=0.3)

plt.savefig("sleep_histogram.png", dpi=300, bbox_inches="tight")
plt.show()

#creating a histogram of sleep hours
screen_values = data["screen_time_hours"].dropna()

screen_max = int(np.ceil(screen_values.max()))
screen_bins = np.arange(0, screen_max + 2, 1)

#plotting histogram
plt.figure(figsize=(8, 5))

plt.hist(
    screen_values,
    bins=screen_bins,
    edgecolor="black",
    color="lightgreen"
)

plt.xlabel("Screen Time Hours")
plt.ylabel("Number of Students")
plt.title("Distribution of Student Screen Time")
plt.xticks(screen_bins)
plt.grid(axis="y", alpha=0.3)

plt.savefig("screen_time_histogram.png", dpi=300, bbox_inches="tight")
plt.show()


#working on line fitting plotting

#converting stress levels to numbered scores
stress_scores = {"Low": 1, "Medium": 2, "High": 3}

data["stress_score"] = data["stress_level"].map(stress_scores)

def f(x, m, b):
    return m * x + b


def linefit(x, y):
    N = len(y)

    Ex = np.sum(x) / N
    Ey = np.sum(y) / N
    Exx = np.sum(x ** 2) / N
    Exy = np.sum(x * y) / N

    m_best = (Exy - Ex * Ey) / (Exx - Ex ** 2)
    b_best = (Exx * Ey - Ex * Exy) / (Exx - Ex ** 2)

    return m_best, b_best


#using average stress we previously calculated for each stress level^^^
#we'll fit sleep hours to average stress
sleep_stress = data.groupby(
    "sleep_hours",
    as_index=False
)["stress_score"].mean()

x = sleep_stress["sleep_hours"].to_numpy()
y = sleep_stress["stress_score"].to_numpy()

m_sleep, b_sleep = linefit(x, y)

fit_values = f(x, m_sleep, b_sleep)

chi_squared = np.sum((fit_values - y) ** 2)

print(f"Sleep line slope: {m_sleep:.3f}")
print(f"Sleep line intercept: {b_sleep:.3f}")
print(f"Sleep chi-squared: {chi_squared:.3f}")

#plot graph
plt.figure(figsize=(8, 5))

plt.plot(x, y, "o", label="Average stress by sleep hours")

plt.plot(x, fit_values, color="red", label="Best-fit line")

plt.xlabel("Sleep Hours")
plt.ylabel("Average Stress Score")
plt.title("Sleep Hours and Average Stress Level")
plt.yticks([1, 2, 3], ["Low", "Medium", "High"])
plt.legend()
plt.grid(alpha=0.3)

plt.savefig("sleep_stress_line_fit.png", dpi=300, bbox_inches="tight")

plt.show()


#same for screen time
screen_stress = data.groupby(
    "screen_time_hours",
    as_index=False
)["stress_score"].mean()

x_screen = screen_stress["screen_time_hours"].to_numpy()
y_screen = screen_stress["stress_score"].to_numpy()

m_screen, b_screen = linefit(x_screen, y_screen)

screen_fit_values = f(
    x_screen,
    m_screen,
    b_screen
)

print(f"Screen-time line slope: {m_screen:.3f}")
print(f"Screen-time line intercept: {b_screen:.3f}")

#plotting
plt.figure(figsize=(8, 5))

plt.plot(
    x_screen,
    y_screen,
    "o",
    label="Average stress by screen time"
)

plt.plot(
    x_screen,
    screen_fit_values,
    color="red",
    label="Best-fit line"
)

plt.xlabel("Screen-Time Hours")
plt.ylabel("Average Stress Score")
plt.title("Screen Time and Average Stress Level")
plt.yticks([1, 2, 3], ["Low", "Medium", "High"])
plt.legend()
plt.grid(alpha=0.3)

plt.savefig(
    "screen_stress_line_fit.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()