def get_user_input():
    weight = float(input("Weight (kg):"))
    height = float(input("Height (m):"))

    return weight, height


def calculate_bmi(weight, height):
    return weight // (height**2)  # convert to float with //


def get_result_bmi(bmi):
    print("\nBMI Result:")
    if bmi < 18.5:
        print("== Under weight ==")
    elif 18.5 <= bmi < 25:
        print("== Normal ==")
    elif 25 <= bmi < 30:
        print("== Over Weight ==")
    elif 30 <= bmi < 35:
        print("== Obese ==")
    else:
        print("== Extremely Obese ==")


if __name__ == "__main__":
    weight, height = get_user_input()
    bmi = calculate_bmi(weight, height)

    get_result_bmi(bmi)
