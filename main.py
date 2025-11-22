import random
def pick_random_side():
    side=['1','2','3','4','5','6']
    result=random.choice(side)

    pro=side.count('6')/len(side)
    print(f"probability of picking 6 is : {pro}")
    if result=='6':
        return '6th side was picked'
    else:
        return 'better luck next time'
    
res=pick_random_side()
print(res)