class ParkingSystem:
    # Even on an easy question, ask one clarifying question, like whether car type can fall outside 1 to 3

    # Runtime: O(1) for all operations, space is constant as well

    def __init__(self, big:int, medium:int, small:int) -> None:
        self.space = [big, medium, small]

    def addCar(self, carType:int) -> bool:
        if self.space[carType - 1] == 0:
            return False
        self.space[carType - 1] -= 1
        return True

# API Testing
parkingSystem = ParkingSystem(1, 1, 0)
assert parkingSystem.addCar(3) == False, "(1) no space for small car initially"
assert parkingSystem.addCar(2) == True, "(2) adding first medium car"
assert parkingSystem.addCar(1) == True, "(3) adding first large car"
assert parkingSystem.addCar(2) == False, "(4) invalid adding second medium car"
assert parkingSystem.addCar(1) == False, "(5) invalid adding second large car"