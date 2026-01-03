books = {
    "The Great Gatsby": 15.99,
    "To Kill a Mockingbird": 12.49,
    "1984": 10.99,
    "Pride and Prejudice": 9.99,
    "Moby Dick": 8.99
}
backup_books=books.copy()    #for backup
  # to print prices and books
    
total_price=sum("The total sum of the prices: ",books.values())
print(total_price)

sold_price = books.pop("1984")
print("Sold book: 1984 for price:", sold_price)

