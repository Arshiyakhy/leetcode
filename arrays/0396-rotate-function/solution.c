/*
 * 396. Rotate Function
 * https://leetcode.com/problems/rotate-function/
 * Submitted in C on LeetCode.
 */

int maxRotateFunction(int* nums, int numsSize) {
    int n = numsSize;
    int sum = 0, f0 = 0;

    for (int i = 0; i < n; i++) {
        sum += nums[i];
        f0  += i * nums[i];   // F(0)
    }

    int max = f0, fk = f0;
    for (int k = 1; k < n; k++) {
        fk = fk + sum - n * nums[n - k];
        if (fk > max) max = fk;
    }
    return max;
}
