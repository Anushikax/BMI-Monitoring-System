import tkinter as tk
from tkinter import messagebox



# CLASS 1: USER

class User:

    def __init__(self, weight, height):

        self.weight = weight
        self.height = height


# CLASS 2: BMI CALCULATOR

class BMICalculator:

    def calculate_bmi(self, weight, height):

        bmi = weight / (height ** 2)

        return bmi

    def get_category(self, bmi):

        if bmi < 18.5:
            return "Underweight"

        elif bmi < 25:
            return "Normal"

        elif bmi < 30:
            return "Overweight"

        else:
            return "Obesity"



# CLASS 3: BMI APPLICATION

class BMIApp:

    def __init__(self, window):

        self.window = window

        self.window.title("BMI Monitoring System")

        self.window.geometry("500x450")

        self.window.configure(bg="lightblue")

        #  TITLE 

        self.title_label = tk.Label(
            self.window,
            text="BMI Monitoring System",
            font=("Arial", 20, "bold"),
            bg="lightblue"
        )

        self.title_label.pack(pady=20)

        #  WEIGHT

        self.weight_label = tk.Label(
            self.window,
            text="Enter Weight (kg):",
            font=("Arial", 12),
            bg="lightblue"
        )

        self.weight_label.pack()

        self.weight_entry = tk.Entry(
            self.window,
            font=("Arial", 12)
        )

        self.weight_entry.pack(pady=10)

        #  HEIGHT 

        self.height_label = tk.Label(
            self.window,
            text="Enter Height (m):",
            font=("Arial", 12),
            bg="lightblue"
        )

        self.height_label.pack()

        self.height_entry = tk.Entry(
            self.window,
            font=("Arial", 12)
        )

        self.height_entry.pack(pady=10)

        #  RESULT LABELS 

        self.result_label = tk.Label(
            self.window,
            text="BMI Result:",
            font=("Arial", 12, "bold"),
            bg="lightblue"
        )

        self.result_label.pack(pady=10)

        self.category_label = tk.Label(
            self.window,
            text="Health Category:",
            font=("Arial", 12, "bold"),
            bg="lightblue"
        )

        self.category_label.pack(pady=10)

        #  BUTTONS 

        self.calculate_button = tk.Button(
            self.window,
            text="Calculate BMI",
            font=("Arial", 12),
            bg="green",
            fg="white",
            command=self.calculate_bmi
        )

        self.calculate_button.pack(pady=10)

        self.reset_button = tk.Button(
            self.window,
            text="Reset",
            font=("Arial", 12),
            bg="red",
            fg="white",
            command=self.reset_fields
        )

        self.reset_button.pack(pady=10)

    # BMI FUNCTION

    def calculate_bmi(self):

        try:

            weight = float(self.weight_entry.get())

            height = float(self.height_entry.get())

            # Validate input

            if weight <= 0 or height <= 0:

                messagebox.showerror(
                    "Invalid Input",
                    "Weight and Height must be positive values."
                )

                return

            # Create User Object

            user = User(weight, height)

            # Create Calculator Object

            calculator = BMICalculator()

            # Calculate BMI

            bmi = calculator.calculate_bmi(
                user.weight,
                user.height
            )

            # Get Category

            category = calculator.get_category(bmi)

            # Display Result

            self.result_label.config(
                text=f"BMI Result: {bmi:.2f}"
            )

            self.category_label.config(
                text=f"Health Category: {category}"
            )

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Please enter numeric values only."
            )

    
    # RESET FUNCTION
    

    def reset_fields(self):

        self.weight_entry.delete(0, tk.END)

        self.height_entry.delete(0, tk.END)

        self.result_label.config(
            text="BMI Result:"
        )

        self.category_label.config(
            text="Health Category:"
        )



# RUN APPLICATION


window = tk.Tk()

app = BMIApp(window)

window.mainloop()