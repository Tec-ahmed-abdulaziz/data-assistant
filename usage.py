def summarize(total_gb, used_gb , days_left):

    remaining = total_gb - used_gb
    per_day = remaining / days_left
    percent = used_gb / total_gb *100
    print (f"your consumption of the package {percent} %")
    print (f"remaining {remaining} for a period {days_left} days")
    print (f"you can consume {per_day} giga in day")


def ask_number(question):


    while True :
        try:
            return float(input(question))
        except ValueError :
            print ("please try again")


def main ():
    total = ask_number("package size in gigabyets :  ")
    used = ask_number("the consumer unitl now in giga:  ")
    days = ask_number("the number of remaining days:  ")

    summarize(total, used , days)


if __name__ == "__main__" :
    main()

