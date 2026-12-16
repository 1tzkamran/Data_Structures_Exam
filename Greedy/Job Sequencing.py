# ------------------------------------------------------------
# Greedy - Job Sequencing with deadlines
# ------------------------------------------------------------
# Every job takes 1 unit of time, has a deadline and a profit.
# A job earns its profit only if it finishes by its deadline.
# Only one job can run at a time. Goal: maximum total profit.
#
# Greedy idea: the most profitable jobs first, as LATE as possible.
#   1) sort jobs by profit, largest first
#   2) put each job in the latest free time slot <= its deadline
#      (leaving earlier slots free for jobs with earlier deadlines)
#   3) if no slot is free, skip the job
# ------------------------------------------------------------


def jobSequencing(jobs):
    # jobs: list of (name, deadline, profit)
    # Do NOT assume the input is sorted: highest profit first
    jobs = sorted(jobs, key=lambda job: job[2], reverse=True)

    maxDeadline = max(job[1] for job in jobs) if jobs else 0
    slots = [None] * maxDeadline      # slots[t] = job done in time slot t + 1
    totalProfit = 0

    for name, deadline, profit in jobs:
        # look for a free slot, starting from the deadline and going back
        for t in range(deadline - 1, -1, -1):
            if slots[t] is None:
                slots[t] = name
                totalProfit += profit
                break

    schedule = [name for name in slots if name is not None]
    return schedule, totalProfit


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
jobs = [("a", 2, 100),
        ("b", 1, 19),
        ("c", 2, 27),
        ("d", 1, 25),
        ("e", 3, 15)]
schedule, profit = jobSequencing(jobs)
print("Schedule:", schedule)      # ['c', 'a', 'e']
print("Profit:  ", profit)        # 142

jobs2 = [("j1", 4, 20), ("j2", 1, 10), ("j3", 1, 40), ("j4", 1, 30)]
print(jobSequencing(jobs2))       # (['j3', 'j1'], 60)
print(jobSequencing([]))          # ([], 0)

# ------------------------------------------------------------
# Complexity  (n = number of jobs, d = largest deadline)
# ------------------------------------------------------------
# Time:  O(n log n + n * d) - sorting, then for each job we may scan up
#        to d slots. Worst case O(n^2) when d is about n.
# Space: O(n + d) - the sorted copy of the jobs and the slots list.
