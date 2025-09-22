# Muhamad Rizki Ramadhan
# No Absen 24



def penjumlahan(a, b):
    return a + b

def pengurangan(a, b):
    return a - b

def perkalian(a, b):
    return a * b

def pembagian(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Tidak bisa membagi dengan nol!"

def exp(a, b):
    return a ** b

num1 = int(input("Masukkan angka pertama : "))
num2 = int(input("Masukkan angka kedua : "))

print(f"Adding {num1} and {num2}: {penjumlahan(num1, num2)}")
print(f"Subtracting {num2} from {num1}: {pengurangan(num1, num2)}")
print(f"Multiplying {num1} and {num2}: {perkalian(num1, num2)}")
print(f"Dividing {num1} by {num2}: {pembagian(num1, num2)}")
print(f"Calculating {num1} to the power of {num2}: {exp(num1, num2)}")

print(f"\nDividing {num1} by 0: {pembagian(num1, 0)}")
print(f"Dividing {num2} by 0: {pembagian(num2, 0)}")

stock_prices = [34.27, 36.09, 35.94, 33.97, 34.58, 
                35.31, 36.41, 44.20, 44.95, 53.56, 
                39.85, 48.71, 45.24, 49.24, 48.52, 
                47.03, 46.59, 42.23, 44.51, 47.61]

def len_list(lst):
    return len(lst)

print(f"Jumlah data harga saham: {len_list(stock_prices)}")

hari = int(input("Pilih hari (1-20): "))

def price_at(hari):
    if 1 <= hari <= 20:
        return stock_prices[hari - 1]
    else:
        return "Hari tidak valid. Silakan pilih antara 1 hingga 20."

result = price_at(hari)
print(f"Harga saham pada hari ke-{hari} adalah: {result}")

a = int(input("Masukkan hari pertama: "))
b = int(input("Masukkan hari kedua: "))

def price_between(a, b):    
    if 1 <= a < b <= 20:
        return stock_prices[a-1:b]
    else:
        return "Hari tidak valid. Pastikan 1 <= hari pertama < hari kedua <= 20."
result_range = price_between(a, b)
print(f"Harga saham dari hari ke-{a} sampai hari ke-{b} adalah: {result_range}")

foods = [
    '🍔 Cheeseburger',
    '🍟 Fries',
    '🥤 Soda',
    '🍦 Ice Cream',
    '🍚 Nasi Goreng',
    '🍲 Seblak',
    '🍗 Ayam Geprek'
]

print(f"Jumlah makanan tersedia: {len_list(foods)}")

def get_item(order):
    if 1 <= order <= len(foods):
        return foods[order - 1]
    else:
        return "Gak ada makanannya"

pesanan = int(input("Mau pesan apa kids? 1.Cheeseburger, 2.Fries, 3.Soda, 4.Ice Cream , 5.Nasi Goreng, 6.Seblak, 7.Ayam Geprek: "))
ojek = get_item(pesanan)
print(ojek, "adalah pesananmu")

kill = int(input("How many kills do you have? "))
assist = int(input("How many assists do you have? "))
death = int(input("How many deaths do you have? "))

def kill_count(kill):
    if kill >= 20:
        return "You are the winner"
    if kill >= 10 and kill < 20:
        return "You are the semi-winner"
    if kill >= 1 and kill < 10:
        return "You are the loser"
    return "You are the noob"

def kda(kill, assist, death):
    if death == 0:
        return "KDA: Infinity (no deaths)"
    return f"KDA: {(kill + assist) / death:.2f}"

result_kill = kill_count(kill)
print(result_kill)
print(kda(kill, assist, death))

def greetings(first_name, last_name):
    print (f"Hello, {first_name} {last_name}! Welcome to SMKN 6 Jakarta .")
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
greetings(first_name, last_name)