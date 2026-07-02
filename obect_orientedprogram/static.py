class Employee:

    def __init__(self,name,position):
        self.name = name
        self.position = position

    def info(self):
        return f"{self.name} = {self.position}"
    
    @staticmethod
    def is_valid_position(position):
        valid_position = ["mate","cashier","cook","manager","security"]
        return position in valid_position
    
employee1 = Employee("Sohan","Manager")
employee2 = Employee("Rakesh","cashier")
employee3 = Employee("Sohan","cook")

print(Employee.is_valid_position("manager"))
print(employee1.info())
print(employee2.info())
print(employee3.info())