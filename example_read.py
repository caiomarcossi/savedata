from savedata import SaveData

sd=SaveData("config.json")
sd.load()
number=sd.read("number")
code=sd.read("code")
verified=sd.read("verified")
print(f"Number is {number}, code is {code}, verified is {verified}")
