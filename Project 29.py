class Vehicle:
    def __init__(self, seating_capacity):
        self.seating_capacity = seating_capacity

    def fare(self):
        # Default fare: seating capacity * 100
        return self.seating_capacity * 100


class Bus(Vehicle):
    def __init__(self, seating_capacity=50):
        super().__init__(seating_capacity)

    # Overriding fare() method
    def fare(self):
        base_fare = super().fare()
        maintenance_charge = base_fare * 0.10
        return base_fare + maintenance_charge


# Create Bus object
bus = Bus()

print("Total Bus Fare:", bus.fare())
