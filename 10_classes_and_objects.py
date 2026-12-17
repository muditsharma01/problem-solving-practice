
class Time:

    def getTime(self):
        while True:
            self.hour = int(input("Hour: "))

            if self.hour < 0 or self.hour > 23:
                print("Please type correct hours (0-23)")
                continue

            self.minute = int(input("Minute: "))

            if self.minute < 0 or self.minute > 59:
                print("Please type correct minutes (0-59)")
                continue

            self.seconds = int(input("Seconds: "))

            if self.seconds < 0 or self.seconds > 59:
                print("Please type correct seconds (0-59)")
                continue

            break

    def displayTime(self):
        print(f"{self.hour:02d}:{self.minute:02d}:{self.seconds:02d}")

    def addTime(self, next_time):
        print(f"Time : {self.hour:02d}:{self.minute:02d}:{self.seconds:02d} + {next_time.hour:02d}:{next_time.minute:02d}:{next_time.seconds:02d} will be: ")
    	# add_hours = self.hour + next_time.hour 
    	# if add_hours > 23:
    	# 	rem_hour = (add_hours - 23) + 0
        add_seconds = self.seconds + next_time.seconds
        rem_seconds = add_seconds % 60
        carry_second = add_seconds // 60

        add_minutes = self.minute + next_time.minute + carry_second
        rem_minutes = add_minutes % 60
        carry_minute = add_minutes // 60

        add_hours = self.hour + next_time.hour + carry_minute
        rem_hours = add_hours % 24

        print(f"{rem_hours:02d}:{rem_minutes:02d}:{rem_seconds:02d}")


t1 = Time()
t2 = Time()

print("Enter First Time:")
t1.getTime()

print("\nEnter Second Time:")
t2.getTime()

print("\nTime Addition:")
t1.addTime(t2)
