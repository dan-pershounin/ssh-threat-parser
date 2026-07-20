from datetime import datetime
with open ('/var/log/auth.log', 'r') as file:
    ips = set()
    for line in file:
        if "sshd" in line and "Failed password" in line:
            words = line.split()
            ipidx = words.index("from")+1
            ips.add(words[ipidx])
with open ("Bad_ips.txt", "w") as file:
    for ip in ips:
        if(ip[:8] == "192.168."):
            ip = "1.1.1.1"
        #file.write(ip+'\n')
        response = requests.get(f"http://ip-api.com/json/{ip}").json()

        timestamp = (datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        qip = (response.get('query'))
        country = (response.get('country'))
        city = (response.get('city'))
        isp  = (response.get('isp'))
        file.write(f"{timestamp} - {qip} - {city} - {isp}\n")
        
 

