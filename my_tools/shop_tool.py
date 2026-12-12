def find_discount(total):
    if total>=2000:
        return total*20/100
    elif total>=1000:
        return total*10/100
    elif total>=500:
        return total*5/100
    else:
        return 0
def add_gst(amount):
    return amount+amount*18/100