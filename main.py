def collectValue(Color):
    Feed = input("Insert {}: ".format(Color))

    try:
        Value = int(Feed)

    except ValueError:
        raise Exception('"{}" is non-numeric value.'.format(Feed))

    if Value < 0 or Value > 255:
        raise Exception('Value "{}" is out of the range 0-255.'.format(Value))

    return Value


def main():
    print("Program starting.")

    try:
        Red = collectValue("red")
        Green = collectValue("green")
        Blue = collectValue("blue")

        Hex = "#{:02x}{:02x}{:02x}".format(Red, Green, Blue)

        print("RGB Details:")
        print("- Red {} ({:08b})".format(Red, Red))
        print("- Green {} ({:08b})".format(Green, Green))
        print("- Blue {} ({:08b})".format(Blue, Blue))
        print("- Hex {}".format(Hex))

    except Exception as Error:
        print(Error)
        print("Couldn't perform the designed task due to the invalid input values.")

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()