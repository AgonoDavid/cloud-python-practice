
# JSON .load()
# import json

# with open ("server.json", "r") as file:
#     server = json.load(file)


# print(server['server'])

# import json

# with open('servers.json') as file:
#     servers = json.load(file)

# print(type(servers))
# print(servers[0]["name"])

#JSON .dump()

import json

report = {"total": 3, "running": 2}

with open("report.json", "w") as file:
    json.dump(report, file, indent=2)

print(json.dumps(report))

