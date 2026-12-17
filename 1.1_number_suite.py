# Name: Ravi Sharma
# Roll Number: RU-25-11147
# Unit: Unit 1
# Question Number: 1.1

while True:
    print("\n1. Prime & Prime Factors\n2. Armstrong & Palindrome\n3. GCD & LCM\n4. Pyramid Pattern\n5. Future Feature\n6. Exit")
    ch = input("Choice: ").strip()

    if ch not in {"1", "2", "3", "4", "5", "6"}:
        print("Invalid choice.")
        continue
    if ch == "6":
        break
    if ch == "5":
        pass
        print("Reserved for future option.")
        continue

    try:
        if ch == "1":
            n = int(input("Enter integer: "))
            prime = n > 1 and all(n % i != 0 for i in range(2, int(abs(n) ** 0.5) + 1))
            num, factors = abs(n), []
            d = 2
            while d * d <= num:
                while num % d == 0:
                    factors.append(d)
                    num //= d
                d += 1
            if num > 1:
                factors.append(num)
            print("Prime:", prime, "| Prime factors:", factors)

        elif ch == "2":
            n = int(input("Enter integer: "))
            s = str(abs(n))
            arm = n >= 0 and sum(int(d) ** len(s) for d in s) == n
            pal = s == s[::-1]
            print("Armstrong:", arm, "| Palindrome:", pal)

        elif ch == "3":
            a = int(input("First integer: "))
            b = int(input("Second integer: "))
            x, y = abs(a), abs(b)
            while y:
                x, y = y, x % y
            gcd = x
            lcm = (abs(a) * abs(b)) // gcd if gcd else 0
            print("GCD:", gcd, "| LCM:", lcm)

        elif ch == "4":
            rows = int(input("Rows: "))
            for r in range(1, rows + 1):
                left = "".join(str(k) for k in range(1, r + 1))
                right = "".join(str(k) for k in range(r - 1, 0, -1))
                print(" " * (rows - r) + left + right)
    except ValueError:
        print("Please enter a valid number.")
