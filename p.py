# ### 💰 12. **r**

# Convert USD ↔ PKR using a fixed rate (e.g., 1 USD = 280 PKR).
# Ask for currency type and amount, then print the result.

# *(Concepts: Conditionals, Input, Math)*

# ---

# 💰 Currency Converter: USD ↔ PKR

# Fixed conversion rate
USD_TO_PKR = 280  # 1 USD = 280 PKR

print("🌍 Currency Converter (USD ↔ PKR)")
print("------------------------------------")
print("1️⃣  Convert USD to PKR")
print("2️⃣  Convert PKR to USD")

try:
    choice = int(input("\nEnter your choice (1 or 2): "))

    # --- Convert USD → PKR ---
    if choice == 1:
        usd = float(input("Enter amount in USD: $"))
        pkr = usd * USD_TO_PKR
        print(f"💵 {usd:.2f} USD = 🇵🇰 {pkr:.2f} PKR")

    # --- Convert PKR → USD ---
    elif choice == 2:
        pkr = float(input("Enter amount in PKR: ₨"))
        usd = pkr / USD_TO_PKR
        print(f"🇵🇰 {pkr:.2f} PKR = 💵 {usd:.2f} USD")

    else:
        print("⚠️ Invalid choice! Please enter 1 or 2.")

except ValueError:
    print("❌ Please enter a valid number.")
