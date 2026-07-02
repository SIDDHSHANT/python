class Car:
    def __init__(self, Model, year, is_avilable):
        self.Model = Model
        self.year = year
        self.is_avilable = is_avilable

    # creating methods

    def drive(self):
        print(f"I'm driving {self.Model}")

    def stop(self):
        print(f"I'm stopping {self.Model}")