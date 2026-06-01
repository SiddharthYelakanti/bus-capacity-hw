class Vehicle:
    def __init__(self, seating_capacity):
        self.seating_capacity = seating_capacity

    
class bus(Vehicle):
    def __init__(self, seating_capacity):
        Vehicle.__init__(self, seating_capacity)

    def calculate_fare(self):
        total_fare = self.seating_capacity * 100
        final_fare = total_fare + (total_fare * 10/100)
        print("Total fare is:", final_fare)

s = int(input("Enter seating capacity of bus: "))
obj = bus(s)
obj.calculate_fare()
