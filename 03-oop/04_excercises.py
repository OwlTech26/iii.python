# 1. Fill in the Line class methods to accept coordinates as a pair of tuples and return the slope and distance of the line.
class Line:
    
    def __init__(self,coor1,coor2):
        self.coor1 = coor1
        self.coor2 = coor2
    
    def distance(self):
        return ((self.coor2[0] - self.coor1[0])**2 + (self.coor2[1] - self.coor1[1])**2)**0.5
    
    def slope(self):
        return (self.coor2[1] - self.coor1[1]) / (self.coor2[0] - self.coor1[0])

coordinate1 = (3,2)
coordinate2 = (8,10)
li = Line(coordinate1,coordinate2)
print(li.distance(), li.slope())

# 2. Fill in the class
import math

class Cylinder:
    def __init__(self,height=1,radius=1):
        self.height = height
        self.radius = radius
        
    def volume(self):
        return (self.radius **2 * math.pi) * self.height
    
    def surface_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

c = Cylinder(2,3)
print(c.volume(), c.surface_area())

# 3. Create a bank account class that has two attributes: owner, balance and two methods: deposit, withdraw
# As an added requirement, withdrawals may not exceed the available balance.
# Instantiate your class, make several deposits and withdrawals, and test to make sure the account can't be overdrawn.
class Account:
    def __init__(self, owner="N/A", balance=0):
        self.owner = owner
        self.balance = balance

    def __str__(self):
        return f"Account owner:   {self.owner}\nAccount balance: ${self.balance}"

    def deposit(self, dep_amt):
        self.balance += dep_amt
        print("Deposit Accepted")

    def withdraw(self, wd_amt):
        if self.balance >= wd_amt:
            self.balance -= wd_amt
            print("Withdrawal Accepted")
        else:
            print("Funds Unavailable!")
    
acct1 = Account('Jose',100)
print(acct1)
print(acct1.owner, acct1.balance)
acct1.deposit(50)
acct1.withdraw(75)
acct1.withdraw(500)