from savedata import SaveData

sd=SaveData("config.json")
sd.add("number", 20)
sd.add("code", "python")
sd.add("verified", True)
sd.save()