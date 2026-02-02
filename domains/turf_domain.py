from turfbooking.models.turf import Turf
class TurfDomain:
    def getall(self,data:list[Turf]):
        print("Inside Turf domain getall")
        print(data)
        return data
    def getturf(self,data:Turf):
        print("Inside Turf domain getturf")
        print(data)
        return data
    def addturf(self,data:Turf):
        return data
    def updateTurfStatus(self,data:Turf):
        return data
    def deleteTurf(self,data):
        return data