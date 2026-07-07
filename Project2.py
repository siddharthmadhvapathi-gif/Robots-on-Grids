import time

def num_paths(m, n):
    # Base case: only one row or one column
    if m == 1 or n == 1:
        return 1
    
    # Recursive case
    return num_paths(m - 1, n) + num_paths(m, n - 1)

def num_paths_memo(m, n):
    memo = {}

    def helper(m, n):
        # Base case
        if m == 1 or n == 1:
            return 1
        
        # If already computed, return stored value
        if (m, n) in memo:
            return memo[(m, n)]
        
        # Store result in dictionary
        memo[(m, n)] = helper(m - 1, n) + helper(m, n - 1)
        return memo[(m, n)]

    return helper(m, n)

start_time = time.time()
print(num_paths(15,14))
end_time = time.time()

start_time_memo = time.time()
print(num_paths_memo(15,14))
end_time_memo = time.time()

print(f"Elapsed time (no memoization): {end_time - start_time} seconds")
print(f"Elapsed time (memoization): {end_time_memo - start_time_memo} seconds")