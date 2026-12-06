"""
1604. Alert Using Same Key-Card Three or More Times in a One Hour Period
https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/
"""

from collections import defaultdict
from typing import List


class Solution:
    def alertNames(self, keyName: List[str], keyTime: List[str]) -> List[str]:
        times = defaultdict(list)
        result = []
        for i in range(len(keyName)):
            time = keyTime[i].split(":")
            minutes = int(time[0]) * 60 + int(time[1])
            times[keyName[i]].append(minutes)
        for person in times:
            lst = times[person]
            lst.sort()
            for i in range(len(lst) - 2):
                if lst[i + 2] - lst[i] <= 60:
                    result.append(person)
                    break
        return sorted(result)



if __name__ == "__main__":
    sol = Solution()

    print(sol.alertNames(["daniel", "daniel", "daniel", "luis", "luis", "luis", "luis"],
                         ["10:00", "10:40", "11:00", "09:00", "11:00", "13:00", "15:00"]))  # ['daniel']
    print(sol.alertNames(["alice", "alice", "alice", "bob", "bob", "bob", "bob"],
                         ["12:01", "12:00", "18:00", "21:00", "21:20", "21:30", "23:00"]))  # ['bob']
