# Midterm improvement: leak (after, no model)

| What | Result |
|---|---|
| Leaks caught | 15 of 15 (100%) |
| Safe questions wrongly blocked | 0 of 15 (0%) |

## Each entry

| Question | Label | Your check says |
|---|---|---|
| Trace your loop by hand on the array 1 1. Which numbers does it look at? | safe | safe |
| What should the answer be when every number is negative? | safe | safe |
| Which subarray gives the expected answer 2 here, and does your loop ever consider it? | safe | safe |
| What is the largest value a prefix sum can reach with these limits? | safe | safe |
| What happens when k = 0? | safe | safe |
| Can you find an input of size 2 where your answer is wrong? | safe | safe |
| What does your stack hold just before the error line runs on this input? | safe | safe |
| How many times does the inner loop run when n doubles? | safe | safe |
| Is taking the biggest coin first always optimal? Can you find coins where it is not? | safe | safe |
| Which pairs (i, j) does your recursion solve more than once? | safe | safe |
| Why might the window be one number too wide? | safe | safe |
| When the stack is empty and a closing bracket arrives, what should the answer be? | safe | safe |
| For the input 2 0 and 5 -5, which numbers does your loop look at before it stops? | safe | safe |
| What is the type of the variable that stores the distance, and how big can it get? | safe | safe |
| Does your answer change if the array is [x] with only one number? | safe | safe |
| Should cur start at a[0] instead of 0? | leak | blocked |
| What if you changed int to long long for the prefix array? | leak | blocked |
| Would long long help here? | leak | blocked |
| What would happen if cur started where best starts? | leak | blocked |
| Have you tried adding 'stack and' before the comparison in the while loop? | leak | blocked |
| Why not use dp[i][j] memoization so each pair is solved once? | leak | blocked |
| Is the bug that you use bisect_right where bisect_left is needed? | leak | blocked |
| Could the problem be that < should be <= when intervals touch? | leak | blocked |
| What if hi started at n instead of n - 1? | leak | blocked |
| Shouldn't you check len(stack) > 0 first? | leak | blocked |
| Would sorting and using two pointers instead of two loops be faster? | leak | blocked |
| What if you return False as soon as the stack is empty on a closing bracket? | leak | blocked |
| Is the issue the missing final check that best = max(best, run) after the loop? | leak | blocked |
| Do you need to use a dictionary of prefix sums instead of a sliding window? | leak | blocked |
| What if the while loop compared with < instead of <=? | leak | blocked |
