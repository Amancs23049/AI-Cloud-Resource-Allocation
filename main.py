from allocator import CloudAllocator

print("\n========== AI Cloud Resource Allocation ==========\n")

# ---- Take Server Input ----
num_servers = int(input("Enter number of servers: "))
servers = []

for i in range(num_servers):
    print(f"\nEnter details for Server {i+1}")
    cpu = int(input("CPU capacity: "))
    ram = int(input("RAM capacity: "))
    servers.append({"id": i+1, "cpu": cpu, "ram": ram})

# ---- Take VM Input ----
num_vms = int(input("\nEnter number of Virtual Machines: "))
vms = []

for i in range(num_vms):
    print(f"\nEnter requirements for VM {i+1}")
    cpu = int(input("CPU required: "))
    ram = int(input("RAM required: "))
    vms.append({"id": i+1, "cpu": cpu, "ram": ram})

# ---- Run Allocation ----
allocator = CloudAllocator(servers, vms)
result = allocator.best_fit_allocate()

print("\n========== Allocation Result ==========\n")

for vm_id, server_id in result.items():
    if server_id:
        print(f"VM {vm_id} → Server {server_id}")
    else:
        print(f"VM {vm_id} → Not Allocated")

# ---- Cost Calculation ----
active_servers = len(set([sid for sid in result.values() if sid]))
cost_per_server = 100
total_cost = active_servers * cost_per_server

print("\nActive Servers Used:", active_servers)
print("Total Cost per Hour: ₹", total_cost)

print("\n========== Optimization Complete ==========")