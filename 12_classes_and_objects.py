class Fraction:

    def getFraction(self):
        while True:
            self.num = int(input("Numerator: "))
            self.den = int(input("Denominator: "))
            if self.den  == 0:
                continue
            break

    def displayFraction(self):

        print(f"{self.num} / {self.den}")

    def simplifyFraction(self):

        gcd = 0

        for i in range(1, self.den + 1):
            if self.num % i == 0 and self.den % i == 0:
                gcd = i

        self.num //= gcd
        self.den //= gcd


    def addFraction(self,next_fraction):
    
        self.upper_cal = (self.num * next_fraction.den) + (next_fraction.num * self.den)
        self.below_cal = self.den * next_fraction.den
        
        gcd = 0                                               
        for i in range(1, min(self.upper_cal, self.below_cal)+1):
            if self.upper_cal % i == 0 and self.below_cal % i == 0:
                gcd = i 

        self.upper_cal //= gcd
        self.below_cal //=gcd 

        print(f"Result : {self.upper_cal}/{self.below_cal}")


f1 = Fraction()
f2 = Fraction()

print("Enter First Fraction:")
f1.getFraction()

print("\nEnter Second Fraction:")
f2.getFraction()

print("\nFirst Fraction:")
f1.displayFraction()

print("\nSecond Fraction:")
f2.displayFraction()

print("\nSimplified First Fraction:")
f1.simplifyFraction()
f1.displayFraction()

print("\nAddition:")
f1.addFraction(f2)