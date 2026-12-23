def summarize(total_gb, used_gb , days_left):

    remaining = total_gb - used_gb
    per_day = remaining / days_left
    percent = used_gb / total_gb *100
    print (f"الاستهلاك من الباقة {percent}")
    print (remaining)
    print (per_day)


summarize(140,95,10)

