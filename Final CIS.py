#Final   Nick  12/17-18

# CIS106 Final Project: Simple Shopping List Tracker
#
# Explanation:
# This program is a beginner friendly shopping list and cost calculator.
# Using a simple window and buttons, you can add items like name, quantity, and
# price, then view them in neat columns with 7% tax and totals, delete an item,
# and save/append the report to shoppingReport.txt.

import tkinter as tk
from tkinter import messagebox, simpledialog

# Variables used across the program
taxRate = 0.07
reportFileName = "shoppingReport.txt"
shoppingItems = []


def formatCurrency(amount):
    # format a number as dollar currency with two decimal places.
    return f"${amount:,.2f}"


def addItem(mainWindow, outputBox):
    # Ask the user for an item, check the input, add it to shoppingItems, and update the display.
    itemName = simpledialog.askstring("Add Item", "Item name:", parent=mainWindow)
    qtyText = simpledialog.askstring("Add Item", "Quantity:", parent=mainWindow)
    priceText = simpledialog.askstring("Add Item", "Unit price ($):", parent=mainWindow)

    if not itemName or not qtyText or not priceText:
        return

    try:
        quantity = int(qtyText.strip())
        unitPrice = float(priceText.strip())
    except ValueError:
        messagebox.showerror("Invalid Input", "Enter a whole number for quantity and a number for price.")
        return

    if quantity <= 0 or unitPrice < 0:
        messagebox.showerror("Invalid Value", "Quantity must be greater than 0 and price cannot be negative.")
        return

    shoppingItems.append({
        "name": itemName.strip(),
        "quantity": quantity,
        "unitPrice": unitPrice
    })
    viewItems(outputBox, False)


def deleteItem(mainWindow, outputBox):
    # Ask for an item name, remove the first match from shoppingItems, and update the display.
    targetName = simpledialog.askstring("Delete Item", "Item name to delete:", parent=mainWindow)
    if not targetName:
        return

    searchName = targetName.strip().lower()
    for index, item in enumerate(shoppingItems):
        if item["name"].lower() == searchName:
            shoppingItems.pop(index)
            viewItems(outputBox, False)
            return

    messagebox.showinfo("Not Found", f"'{targetName.strip()}' was not found.")


def viewItems(outputBox, showNotice):
    # Show all items, subtotals, tax, and final total in neat columns.
    outputBox.delete("1.0", "end")

    if not shoppingItems:
        outputBox.insert("1.0", "No items yet. Click Add to start.")
        if showNotice:
            messagebox.showinfo("View", "Your list is currently empty.")
        return

    lines = [
        f"{'Item':<16} {'Qty':>4} {'Price':>10} {'Total':>10}",
        "-" * 43
    ]
    subtotal = 0.0

    for item in shoppingItems:
        lineTotal = item["quantity"] * item["unitPrice"]
        subtotal = subtotal + lineTotal
        lines.append(
            f"{item['name'][:16]:<16} "
            f"{item['quantity']:>4} "
            f"{formatCurrency(item['unitPrice']):>10} "
            f"{formatCurrency(lineTotal):>10}"
        )

    taxAmount = subtotal * taxRate
    grandTotal = subtotal + taxAmount

    lines.append("-" * 43)
    lines.append(f"{'Subtotal':<32}{formatCurrency(subtotal):>11}")
    lines.append(f"{'Tax (7%)':<32}{formatCurrency(taxAmount):>11}")
    lines.append(f"{'Grand Total':<32}{formatCurrency(grandTotal):>11}")

    outputBox.insert("1.0", "\n".join(lines))
    if showNotice:
        messagebox.showinfo("View", "List refreshed.")


def saveReport(outputBox):
    reportText = outputBox.get("1.0", "end").strip()
    if not reportText or reportText.startswith("No items yet"):
        messagebox.showwarning("Nothing to Save", "Add at least one item before saving.")
        return

    try:
        with open(reportFileName, "a", encoding="utf-8") as reportFile:
            reportFile.write(reportText + "\n\n")
        messagebox.showinfo("Saved", f"Report saved to {reportFileName}.")
    except OSError as fileError:
        messagebox.showerror("File Error", f"Could not save file:\n{fileError}")


def menu(mainWindow, outputBox):
    #  beginner button functions and attach them to the menu bar.
    def onAddClick():
        addItem(mainWindow, outputBox)

    def onDeleteClick():
        deleteItem(mainWindow, outputBox)

    def onViewClick():
        viewItems(outputBox, True)

    def onSaveClick():
        saveReport(outputBox)

    def onExitClick():
        mainWindow.destroy()

    buttonBar = tk.Frame(mainWindow, pady=8)
    buttonBar.pack()

    tk.Button(buttonBar, text="Add", command=onAddClick).pack(side="left", padx=4)
    tk.Button(buttonBar, text="Delete", command=onDeleteClick).pack(side="left", padx=4)
    tk.Button(buttonBar, text="View", command=onViewClick).pack(side="left", padx=4)
    tk.Button(buttonBar, text="Save", command=onSaveClick).pack(side="left", padx=4)
    tk.Button(buttonBar, text="Exit", command=onExitClick).pack(side="left", padx=4)


def main():
    # Load the application window, attach the menu, show the starting list, and run the loop.
    mainWindow = tk.Tk()
    mainWindow.title("CIS106 Final Project - Shopping Tracker")
    mainWindow.geometry("500x310")

    outputBox = tk.Text(mainWindow, font=("Courier New", 10), height=12, width=56)
    outputBox.pack(padx=10, pady=10)

    menu(mainWindow, outputBox)
    viewItems(outputBox, False)

    mainWindow.mainloop()


if __name__ == "__main__":
    main()

