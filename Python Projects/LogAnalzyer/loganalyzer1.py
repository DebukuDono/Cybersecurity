import json
import csv

failedip={}
successip={}
countf=0
counts=0
f=open("test.txt", "r+")
for line in f:
    print(line.split())
    b=line.split()
    ip=b[0]
    if "Failed" in line:
        countf+=1
        if ip in failedip:
            failedip[ip]+=1
        else:
            if(ip not in failedip):
                failedip[ip]=1
    if "Successful" in line:
        counts+=1
        if(ip not in successip):
            successip[ip]=1
        else:
            if(ip in successip):
                successip[ip]+=1

print(countf)
print(counts)
print(failedip)
print(successip)

reports = {"Successful ip count: ": counts,
          "Successful ips: ": str(successip)}

reportf = {"Successful ip count: ": countf,
          "Successful ips: ": str(failedip)}



f.close()

with open("report1.txt", "w+") as f1:
    f1.write("=====CYBERLOG=====\n")
    f1.write("Total successful ips: "+str(counts)+"\n")
    f1.write("Total failed ips: "+str(countf)+"\n")
    f1.write("successips: "+str(successip)+"\n")
    f1.write("failedips: "+str(failedip)+"\n")

with open("report1.json","w+") as f2:
    json.dump(reports,f2)

with open("report2.json", "w+") as f3:
    json.dump(reportf,f3)


with open("report2.csv","w+") as f4:
    writer=csv.writer(f4)
    writer.writerow(["Successful ips, Count"])
    for ip,count in successip.items():
        writer.writerow([ip,count])

    writer.writerow(["Failed ips, Count"])
    for ip,count in failedip.items():
        writer.writerow([ip,count])





#Extra things to add for the app
#1. Date Filter
#2. Learn data collection




