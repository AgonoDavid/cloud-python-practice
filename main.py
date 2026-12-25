# JSON .load()

# with open ("server.json", "r") as file:
#     server = json.load(file)


# print(server['server'])

# import json

# with open('servers.json') as file:
#     servers = json.load(file)

# print(type(servers))
# print(servers[0]["name"])

#JSON .dump()

# import json

# report = {"total": 3, "running": 2}

# with open("report.json", "w") as file:
#     json.dump(report, file, indent=2)

# print(json.dumps(report))


###TASK PROJECT

import json


try:

    with open("servers.json") as file:
        servers = json.load(file)

    report = {
        "total" : 0,
        "running" : 0,
        "stopped" : 0,
        "server_with_cpu_above_80" : 0
    }

    for server in servers:
        report['total'] += 1

        if server['status'] == "running":
            report['running'] += 1
        elif server['status'] == "stopped":
            report['stopped'] += 1
        elif server['cpu'] >= 80:
            report['server_with_cpu_above_80'] += 1

    with open("report.json", "w") as file:
        json.dump(report, file, indent=2)

    print('Report generated successfully')


except FileNotFoundError:
    print("The server data file was not found")

except json.JSONDecodeError:
    print("The json file contains invalid data")


else:
    print("server check completed")


