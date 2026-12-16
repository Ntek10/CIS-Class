#M16p2.py  Nick  12/16

import tkinter as tk


def formatMoney(amount):
    """Turn a number into a dollar string with 2 decimal places."""
    return f"${amount:,.2f}"


def saveLineToFile(fileName, textToSave):
    """Create the file if missing, or append to it if it already exists."""
    with open(fileName, "a", encoding="utf-8") as fileObject:
        fileObject.write(textToSave + "\n")


class CalculatorFileWindow:
    """Simple GUI that calculates item totals, shows them, and appends to a file."""

    def __init__(self, mainWindow):
        """Set up the window, file name, and input/output widgets."""
        self.mainWindow = mainWindow
        self.mainWindow.title("Problem 2 - Item Total & Save")
        self.mainWindow.geometry("430x285")
        self.fileName = "itemResults.txt"

        tk.Label(mainWindow, text="Item Name:").pack()
        self.itemEntry = tk.Entry(mainWindow)
        self.itemEntry.pack()

        tk.Label(mainWindow, text="Quantity:").pack()
        self.quantityEntry = tk.Entry(mainWindow)
        self.quantityEntry.pack()

        tk.Label(mainWindow, text="Price ($):").pack()
        self.priceEntry = tk.Entry(mainWindow)
        self.priceEntry.pack()

        tk.Button(mainWindow, text="Calculate & Save", command=self.calculateAndSave).pack(pady=8)

        self.resultBox = tk.Text(mainWindow, height=7, width=42, font=("Courier New", 10))
        self.resultBox.pack()

        self.statusLabel = tk.Label(mainWindow, text=f"Saving to: {self.fileName}")
        self.statusLabel.pack(pady=4)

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

    def calculateAndSave(self):
        """Calculate results, display them in the GUI, and append them to a file."""
        try:
            itemName, quantity, price = self.getInputs()
            subtotal, tax, total = self.computeTotals(quantity, price)
            outputText = self.makeAlignedText(itemName, quantity, price, subtotal, tax, total)

            self.resultBox.delete("1.0", "end")
            self.resultBox.insert("1.0", outputText)

            saveLineToFile(self.fileName, outputText)
            self.statusLabel.config(text=f"Saved to {self.fileName}")
        except ValueError:
            self.resultBox.delete("1.0", "end")
            self.resultBox.insert("1.0", "Please enter valid numbers.")


def startApp():
    """Start the Tkinter window for Problem 2."""
    mainWindow = tk.Tk()
    CalculatorFileWindow(mainWindow)
    mainWindow.mainloop()


if __name__ == "__main__":
    startApp()
