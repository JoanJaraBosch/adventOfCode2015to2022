from src import (day1, day2)


if __name__ == '__main__':

    x = input("Which puzzle do you want to solve?: ")
    boucle = True
    while boucle:
        if int(x) == 1:
            day1.puzzle1()
            day1.puzzle2()
        elif int(x) == 2:
            day2.puzzle1()
            day2.puzzle2()
        else:
            print("Not a valid puzzle")

        answer = input("Do you want to keep solving puzzles? (Y/n)")
        if str(answer).upper() != "Y":
            boucle = False
