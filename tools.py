def calculator(expression):
    try:
        result = eval(expression)
        return result
    except:
        return "Invalid calculation"
if __name__ == "__main__":
    print(calculator("125 * 48"))