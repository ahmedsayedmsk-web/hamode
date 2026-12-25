import os, time, random, string, urllib.request, json
p = input("Enter Password: ")
if p != "Hamode1":
    print("Wrong Password!")
    exit()
while True:
    os.system("clear")
    print("\033[91m")
    os.system("figlet -f big HAMODE")
    print("\033[93m        ~ B E M S I ~\033[0m")
    print("\033[92m================================\033[0m")
    print(" 1 - Matrix Hacker Screen")
    print(" 2 - Pro Game Names")
    print(" 3 - Fake System Scan")
    print(" 4 - IP Lookup")
    print(" 5 - Secret Code")
    print(" 0 - Exit")
    print("\033[92m================================\033[0m")
    c = input("\033[96mHamode >> \033[0m")
    if c=="1":
        chars=string.ascii_letters+string.digits+"@#$%*"
        for i in range(400):
            print("\033[92m"+"".join(random.choice(chars) for _ in range(55))+"\033[0m")
            time.sleep(0.02)
        input("Press Enter...")
    elif c=="2":
        s=["Shadow","Ghost","Dragon","Sniper","Wolf","King"]
        e=["Killer","Legend","Master","Hunter","Pro","FF"]
        for i in range(15):
            n=random.choice(s)+random.choice(e)+str(random.randint(10,999))
            print("\033[96m"+n+"\033[0m"); time.sleep(0.2)
        input("Press Enter...")
    elif c=="3":
        for x in ["Scanning device...","Checking files...","Location: Cairo, Egypt","Status: 100% Safe"]:
            print("\033[92m[+] "+x+"\033[0m"); time.sleep(0.6)
        input("Press Enter...")
    elif c=="4":
        ip = input("Write IP: ")
        print("\033[92m[+] Searching...\033[0m")
        try:
            url = "http://ip-api.com/json/" + ip
            data = json.loads(urllib.request.urlopen(url).read())
            if data["status"] == "success":
                print("\033[96mIP:      \033[0m", data.get("query"))
                print("\033[96mCountry: \033[0m", data.get("country"))
                print("\033[96mCity:    \033[0m", data.get("city"))
                print("\033[96mRegion:  \033[0m", data.get("regionName"))
                print("\033[96mISP:     \033[0m", data.get("isp"))
                print("\033[96mTimezone:\033[0m", data.get("timezone"))
                print("\033[96mLat/Lon: \033[0m", data.get("lat"), data.get("lon"))
            else:
                print("\033[91mWrong IP\033[0m")
        except:
            print("\033[91mNo internet or wrong IP\033[0m")
        input("Press Enter...")
    elif c=="0":
        break
    elif c=="5":
        print("1 - Encrypt")
        print("2 - Decrypt")
        t=input(">> ")
        msg=input("Write message: ")
        out=""
        for ch in msg:
            if ch.isalpha():
                base=65 if ch.isupper() else 97
                shift=3 if t=="1" else -3
                out+=chr((ord(ch)-base+shift)%26+base)
            else:
                out+=ch
        print("Result:",out)
        input("Press Enter...")
