def knapsack(value_weight,max_weight,res,vw):
    if vw[1] == max_weight: 
        res[0] = max(vw[0],res[0])
        res[1] = max(vw[1],res[1])
        return True
    
    for v,w in value_weight:
        # v -> value
        # w -> weight
        
        if vw[1]+w > max_weight:
            continue
        
        vw[0] += v
        vw[1] += w
        
        knapsack(value_weight,max_weight,res,vw)
            # # finding the max value and storing to the result
            # res[0] = max(res[0],vw[0])
        #backtraking
        vw[0] -= v
        vw[1] -= w


    return False

value_weight = [[60,10],[100,20],[120,30]]
max_weight = 50
vw = [0,0]
res = [0,0]
knapsack(value_weight,max_weight,res,vw)

print(res)
        