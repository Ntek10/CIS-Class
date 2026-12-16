#M16p1.py  12/15  Nick

import tkinter as tk


def formatMoney(amount):
    """Turn a number into a dollar string with 2 decimal places."""
    return f"${amount:,.2f}"


class SimpleCalculatorWindow:
    """Simple GUI that gets item info, calculates totals, and shows aligned output."""

    def __init__(self, mainWindow):
        """Set up the window and create the input and output boxes."""
        self.mainWindow = mainWindow
        self.mainWindow.title("Problem 1 - Item Total")
        self.mainWindow.geometry("430x260")

        tk.Label(mainWindow, text="Item Name:").pack()
        self.itemEntry = tk.Entry(mainWindow)
        self.itemEntry.pack()

        tk.Label(mainWindow, text="Quantity:").pack()
        self.quantityEntry = tk.Entry(mainWindow)
        self.quantityEntry.pack()

        tk.Label(mainWindow, text="Price ($):").pack()
        self.priceEntry = tk.Entry(mainWindow)
        self.priceEntry.pack()

        tk.Button(mainWindow, text="Calculate", command=self.calculateAndShow).pack(pady=8)

        self.resultBox = tk.Text(mainWindow, height=7, width=42, font=("Courier New", 10))
        self.resultBox.pack()

    def getInputs(self):
        """Read and convert user input from the entry boxes."""
        itemName = self.itemEntry.get().strip()
        quantity = int(self.quantityEntry.get())
        price = float(self.priceEntry.get())
        return itemName, quantity, price

    def computeTotals(self, quantity, price):
        """Calculate subtotal, 7% tax, and final total."""
        subtotal = quantity * price
        tax = subtotal * 0.07
        total = subtotal + tax
        return subtotal, tax, total

    def makeAlignedText(self, itemName, quantity, price, subtotal, tax, total):
        """Format the results into neat, aligned lines."""
        return (
            f"{'Item':<10}: {itemName}\n"
            f"{'Qty':<10}: {quantity}\n"
            f"{'Price':<10}: {formatMoney(price):>10}\n"
            f"{'Subtotal':<10}: {formatMoney(subtotal):>10}\n"
            f"{'Tax':<10}: {formatMoney(tax):>10}\n"
            f"{'Total':<10}: {formatMoney(total):>10}\n"
            + "-" * 24
        )

    def calculateAndShow(self):
        """Run the calculation and show the formatted text in the GUI."""
        try:
            itemName, quantity, price = self.getInputs()
            subtotal, tax, total = self.computeTotals(quantity, price)
            outputText = self.makeAlignedText(itemName, quantity, price, subtotal, tax, total)

            self.resultBox.delete("1.0", "end")
            self.resultBox.insert("1.0", outputText)
        except ValueError:
            self.resultBox.delete("1.0", "end")
            self.resultBox.insert("1.0", "Please enter valid numbers.")


def startApp():
    """Start the Tkinter window for Problem 1."""
    mainWindow = tk.Tk()
    SimpleCalculatorWindow(mainWindow)
    mainWindow.mainloop()


if __name__ == "__main__":
    startApp()
