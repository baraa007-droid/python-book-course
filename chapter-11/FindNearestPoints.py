# Chapter 11 (11.5): read points and display the closest pair.
import NearestPoints


def main():
    number_of_points = int(input("Enter the number of points: "))
    points = []
    print("Enter", number_of_points, "points:")
    for _ in range(number_of_points):
        point = [0, 0]
        point[0], point[1] = eval(
            input("Enter coordinates separated by a comma: "))
        points.append(point)

    p1, p2 = NearestPoints.nearest_points(points)
    print("The closest two points are (" + str(points[p1][0]) + ", "
          + str(points[p1][1]) + ") and (" + str(points[p2][0]) + ", "
          + str(points[p2][1]) + ")")


main()
