/*
 * 287. Find the Duplicate Number
 * https://leetcode.com/problems/find-the-duplicate-number/
 * Submitted in C on LeetCode.
 */

int findDuplicate(int* nums, int numsSize) {
    int slow = nums[0];
    int fast = nums[0];
    do {
        slow = nums[slow];
        fast = nums[nums[fast]];
    } while (slow != fast);
    int entry = nums[0];
    while (entry != slow) {
        entry = nums[entry];
        slow  = nums[slow];
    }
    return entry;
}
