# 9. Ta’til rejalashtiruvchisi
class Expense:
    def __init__(self, category, amount):
        self.category = category   
        self.amount = amount        

    def get_cost(self):
        return self.amount

    def __str__(self):
        return f"{self.category:14} | {self.amount:8.2f}$"



class TransportExpense(Expense):
    def __str__(self):
        return f"✈️  {self.category:12} → {self.amount:7.2f}$"


class AccommodationExpense(Expense):
    def __str__(self):
        return f"🏨  {self.category:12} → {self.amount:7.2f}$"

class FoodExpense(Expense):
    def __str__(self):
        return f"🍽️  {self.category:12} → {self.amount:7.2f}$"


class EntertainmentExpense(Expense):
    def __str__(self):
        return f"🎡  {self.category:12} → {self.amount:7.2f}$"



def show_vacation_budget(expenses):
    print("\n" + "═" * 50)
    print("  TA’TIL XARAJATLARI REJASI  ".center(50))
    print("═" * 50)
    print("Kategoriya          |   Summa ($)")
    print("─" * 50)

    total = 0

    for exp in expenses:
        print(exp)
        total += exp.get_cost()

    print("─" * 50)
    print(f"UMUMIY TA’TIL BYUDJETI:      {total:10.2f}$")
    print("═" * 50 + "\n")


xarajatlar = [
    TransportExpense("Transport (aviachipta)", 320.50),
    AccommodationExpense("Mehmonxona (5 tun)", 480.00),
    FoodExpense("Ovqatlanish", 180.75),
    EntertainmentExpense("Ekskursiyalar", 95.00),
    TransportExpense("Mahalliy transport", 45.20),
]

show_vacation_budget(xarajatlar)


print("\nSizning misol ma'lumotlaringiz:\n")
misol_xarajatlar = [
    TransportExpense("Transport", 200),
    AccommodationExpense("Yashash", 300),
]

show_vacation_budget(misol_xarajatlar)
