class CloudAllocator:
    def __init__(self, servers, vms):
        self.servers = servers
        self.vms = sorted(vms, key=lambda x: (x['cpu'] + x['ram']), reverse=True)
        self.allocation = {}

    def best_fit_allocate(self):
        for vm in self.vms:
            best_server = None
            min_waste = float('inf')

            for server in self.servers:
                if server['cpu'] >= vm['cpu'] and server['ram'] >= vm['ram']:
                    waste = (server['cpu'] - vm['cpu']) + (server['ram'] - vm['ram'])
                    if waste < min_waste:
                        min_waste = waste
                        best_server = server

            if best_server:
                best_server['cpu'] -= vm['cpu']
                best_server['ram'] -= vm['ram']
                self.allocation[vm['id']] = best_server['id']
            else:
                self.allocation[vm['id']] = None

        return self.allocation