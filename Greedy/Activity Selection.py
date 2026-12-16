# ------------------------------------------------------------
# Greedy - Activity Selection
# ------------------------------------------------------------
# Goal: choose the MAXIMUM number of activities that do not overlap.
# Greedy idea: always pick the activity that FINISHES first,
# because it leaves the most time for the remaining activities.
#   1) sort by finish time  -> sort(key=lambda x: x[1])
#   2) select an activity if its start >= finish time of the last selected one
# ------------------------------------------------------------


def activitySelection(activities):
    # Special case: no activities
    if not activities:
        return []

    # Do NOT assume the input is sorted. Sort by FINISH time (index 1).
    activities = sorted(activities, key=lambda x: x[1])

    selected = [activities[0]]          # the first one to finish is always taken
    last_finish = activities[0][1]

    for activity in activities[1:]:
        start, finish = activity
        # no overlap: the next one starts when (or after) the last one finishes
        if start >= last_finish:
            selected.append(activity)
            last_finish = finish

    return selected


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------
# each activity is a tuple (start, finish)
activities = [(5, 9), (1, 2), (3, 4), (0, 6), (5, 7), (8, 9)]

result = activitySelection(activities)
print("Selected activities:", result)       # [(1, 2), (3, 4), (5, 7), (8, 9)]
print("Number of activities:", len(result)) # 4

# ------------------------------------------------------------
# Complexity
# ------------------------------------------------------------
# Time:  O(n log n) - sorting dominates; the selection loop is only O(n).
# Space: O(n) - sorted() creates a new list, and "selected" can hold n items.
