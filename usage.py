def summarize(total_gb, used_gb , days_left):


    if days_left <= 0 :
        raise ValueError ("days_left must be positive")

    remaining = total_gb - used_gb
    return{
        "percent" : used_gb / total_gb *100,
        "remaining" : remaining,
        "per_day" : remaining / days_left,
        
    }
    
    



def ask_number(question):


    while True :
        try:
            return float(input(question))
        except ValueError :
            print ("please try a valid number")


def main ():
    total = ask_number("package size in gigabyets :  ")
    used = ask_number("used so  far in gb :  ")
    days = ask_number("remaining days:  ")
    try:

        result = summarize(total, used , days)
    except ValueError as error:
        print (f"error {error}")
        return

    
    print (f"your consumption of the package {result['percent']} %")
    print (f"remaining {result['remaining']} for a period  days")
    print (f"you can consume {result['per_day']} giga in day")


if __name__ == "__main__" :
    main()

