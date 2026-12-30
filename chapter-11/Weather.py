# Chapter 11 (11.9): daily average temperature and humidity.
# Input (redirected from a file): 240 lines, each
# "day hour temperature humidity" with day 1..10 and hour 1..24.


def main():
    number_of_days = 10
    number_of_hours = 24

    data = []
    for i in range(number_of_days):
        data.append([])
        for _ in range(number_of_hours):
            data[i].append([0, 0])  # [temperature, humidity]

    for _ in range(number_of_days * number_of_hours):
        line = input().strip().split()
        day = int(line[0])
        hour = int(line[1])
        data[day - 1][hour - 1][0] = float(line[2])
        data[day - 1][hour - 1][1] = float(line[3])

    for i in range(number_of_days):
        daily_temperature_total = 0
        daily_humidity_total = 0
        for j in range(number_of_hours):
            daily_temperature_total += data[i][j][0]
            daily_humidity_total += data[i][j][1]
        print("Day", i, "average temperature is",
              daily_temperature_total / number_of_hours)
        print("Day", i, "average humidity is",
              daily_humidity_total / number_of_hours)


main()
