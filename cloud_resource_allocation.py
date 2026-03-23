# cloud_resource_allocation.py

MAX = 20

class Resource:
    def __init__(self, name, capacity, cost):
        self.name = name
        self.capacity = capacity
        self.cost = cost


class User:
    def __init__(self, name, requirement):
        self.name = name
        self.requirement = requirement


# Input
n = int(input("Enter number of resources: "))
m = int(input("Enter number of users: "))

resources = []
users = []

print("\nEnter resource details (name capacity cost):")
for _ in range(n):
    name, capacity, cost = input().split()
    resources.append(Resource(name, int(capacity), int(cost)))

print("\nEnter user task requirements (name requirement):")
for _ in range(m):
    name, requirement = input().split()
    users.append(User(name, int(requirement)))

# Open file
fp = open("cloud_resource_allocation_output.txt", "w")

print("\n--- Resource List ---\n")
fp.write("\n--- Resource List ---\n\n")

for r in resources:
    print(f"{r.name} Capacity:{r.capacity} Cost:{r.cost}")
    fp.write(f"{r.name} Capacity:{r.capacity} Cost:{r.cost}\n")

print("\n--- User Requirements ---\n")
fp.write("\n--- User Requirements ---\n\n")

for u in users:
    print(f"{u.name} Requirement:{u.requirement}")
    fp.write(f"{u.name} Requirement:{u.requirement}\n")

totalCost = 0

print("\n--- Allocation Steps ---")
fp.write("\n--- Allocation Steps ---\n")

for u in users:
    minIndex = -1

    for j in range(n):
        if resources[j].capacity >= u.requirement:
            if minIndex == -1 or resources[j].cost < resources[minIndex].cost:
                minIndex = j

    if minIndex != -1:
        print(f"User {u.name} allocated to {resources[minIndex].name}")
        fp.write(f"User {u.name} allocated to {resources[minIndex].name}\n")

        resources[minIndex].capacity -= u.requirement
        totalCost += resources[minIndex].cost
    else:
        print(f"User {u.name} could not be allocated")
        fp.write(f"User {u.name} could not be allocated\n")

print(f"\nFinal Minimum Cost: {totalCost}")
fp.write(f"\nFinal Minimum Cost: {totalCost}\n")

print("\nTime Complexity: O(n * m)")
fp.write("\nTime Complexity: O(n * m)\n")

fp.close()