def fact(n):
    if (n < 0):
        return None
    
    if (n == 0):
        return 1
    
    dp = [1]
    
    for i in range(1, n+1):
        dp.append(dp[i-1] * i)
    
    return dp[n]

    