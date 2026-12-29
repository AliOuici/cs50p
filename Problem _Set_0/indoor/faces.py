def main():
    text = input("enter text:\n")
    result = convert(text)
    print(result)


def convert(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")
    return text


main()