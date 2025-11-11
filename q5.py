x = ['am', 'is', 'are', 'was', 'were', 'be', 'being', 'been',
     'have', 'has', 'had', 'having',
     'do', 'does', 'did', 'can', 'could', 'may', 'might',
     'shall', 'should', 'will', 'would', 'must', 'ought to']

choice = input("enter your word or ('q' to quit): ")

while True:
    if choice in x:
        print("this is an auxiliary verb")  # ✅ fixed line (comment removed)
    elif choice == 'q':
        break
    else:
        print("please proceed again")

    # ✅ added this line so it keeps asking again
    choice = input("enter your word or ('q' to quit): ")

