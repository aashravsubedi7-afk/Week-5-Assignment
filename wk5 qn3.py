class DeliveryPartner:
    def __init__(self, name, partner_id, deliveries):
        # store partner details
        self.name = name
        self.partner_id = partner_id
        self.deliveries = deliveries

    def total_earning(self):
        pass

    def display(self):
        # show partner information
        print("Name:", self.name)
        print("Deliveries:", self.deliveries)
        print("Total Earning:", self.total_earning())
        print()

class BikeRider(DeliveryPartner):

    def __init__(self, name, partner_id, deliveries, km_travelled):
        super().__init__(name, partner_id, deliveries)
        self.km_travelled = km_travelled

    def total_earning(self):
        # earning for bike rider
        return (80 * self.deliveries) + (5 * self.km_travelled)


class Walker(DeliveryPartner):

    def __init__(self, name, partner_id, deliveries, rainy_deliveries):
        super().__init__(name, partner_id, deliveries)
        self.rainy_deliveries = rainy_deliveries

    def total_earning(self):
        # earning for walker
        return (60 * self.deliveries) + (50 * self.rainy_deliveries)


class CarDriver(DeliveryPartner):

    def __init__(self, name, partner_id, deliveries, fuel_cost):
        super().__init__(name, partner_id, deliveries)
        self.fuel_cost = fuel_cost

    def total_earning(self):
        # earning after fuel cost
        return (120 * self.deliveries) - self.fuel_cost


partners = [
    BikeRider("Santosh Rai", "B-01", 15, 42),
    Walker("Kabita Maharjan", "W-01", 18, 5),
    CarDriver("Roshan KC", "C-01", 20, 850)
]

# display all partners
for partner in partners:
    partner.display()


# find highest earning partner
highest = partners[0]

for partner in partners:
    if partner.total_earning() > highest.total_earning():
        highest = partner

print("Highest Earning Partner:", highest.name)
print("Total Earning:", highest.total_earning())