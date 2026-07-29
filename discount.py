def apply_discount (price, discount):

    if not isinstance(price,(int or float)):
        return "The price should be a number"

    if not isinstance(discount,(int or float)):
        return "The discount should be a number"
    
    if price <=0:
        return "The price should be greater than 0"
    
    if discount < 0 or discount > 100:
        return "The discount should be between 0 and 100"
    
    else:
        discount_amt = (price * discount) / 100
        final_price =  price - discount_amt

        return final_price

apply_discount(100,20)
print(apply_discount(100,20))      