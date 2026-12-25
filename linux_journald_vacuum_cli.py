import os,json
print(json.dumps(dict(tool='Linux_Journald_Vacuum_CLI',load=os.getloadavg())))
