def calculate_fine(days_late):
  if days_late <= 0:
    print("No fine! The book was returned on time.")
  elif days_late <= 5:
    fine = days_late * 10
    print(f"Please pay the fine of Rs.{fine}")
  elif days_late <= 10:
    fine = days_late * 20
    print(f"Please pay the fine of Rs.{fine}")
  elif days_late <= 30:
    fine = days_late * 50
    print(f"Please pay the fine of Rs.{fine}")
  else:
    fine = days_late * 50
    print(f"Please pay the fine of Rs.{fine}. Additionally, your membership has been cancelled for being over 30 days late.")


days_late = int(input("Please enter the number of days: "))
calculate_fine(days_late)
