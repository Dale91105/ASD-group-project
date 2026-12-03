
class Holiday:

    #properties
    def __init__(self, destination="", duration=0, cost=0):
        self.__destination = destination
        self.__duration = duration
        self.__cost = cost

    #Getters
    def getDestination(self):
        return self.__destination

    def getDuration(self):
        return self.__duration

    def getCost(self):
        return self.__cost

    #Setters
    def setDestination(self, destination):
        self.__destination = destination

    def setDuration(self, duration):
        self.__duration = duration

    def setCost(self, cost):
        self.__cost = cost

    #String representation
    def __str__(self):
        return "Holiday{destination=" + self.__destination + ", duration=" + str(self.__duration) + " days, cost=$" + str(self.__cost) + "}"
